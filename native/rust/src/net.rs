use crate::util::hex;
use anyhow::{Context, Result, bail, ensure};
use base64::{Engine, engine::general_purpose::STANDARD};
use rcgen::generate_simple_self_signed;
use rustls::{
    ClientConfig, ClientConnection, DigitallySignedStruct, Error, ServerConfig, ServerConnection,
    SignatureScheme, StreamOwned,
    client::danger::{HandshakeSignatureValid, ServerCertVerified, ServerCertVerifier},
    crypto::{verify_tls12_signature, verify_tls13_signature},
    pki_types::{CertificateDer, PrivatePkcs8KeyDer, ServerName, UnixTime},
};
use sha1::Sha1;
use sha2::{Digest, Sha256};
use std::{
    collections::BTreeMap,
    io::{BufRead, BufReader, Read, Write},
    net::{SocketAddr, TcpStream},
    sync::Arc,
    time::Duration,
};

pub trait Stream: Read + Write + Send {}
impl<T: Read + Write + Send> Stream for T {}
pub type Socket = BufReader<Box<dyn Stream>>;
pub fn plain(sock: TcpStream) -> Socket {
    BufReader::new(Box::new(sock))
}
pub fn connect(addr: SocketAddr) -> Result<TcpStream> {
    let stream = TcpStream::connect_timeout(&addr, Duration::from_secs(3))?;
    stream.set_read_timeout(Some(Duration::from_secs(3)))?;
    stream.set_write_timeout(Some(Duration::from_secs(3)))?;
    Ok(stream)
}
pub fn tls_server() -> Result<(Arc<ServerConfig>, String)> {
    let key = generate_simple_self_signed(vec!["localhost".into()])?;
    let cert = key.cert.der().clone();
    let pin = hex(&Sha256::digest(&cert));
    let cfg = ServerConfig::builder()
        .with_no_client_auth()
        .with_single_cert(
            vec![cert],
            PrivatePkcs8KeyDer::from(key.key_pair.serialize_der()).into(),
        )?;
    Ok((Arc::new(cfg), pin))
}
#[derive(Debug)]
struct Pin(String);
impl ServerCertVerifier for Pin {
    fn verify_server_cert(
        &self,
        cert: &CertificateDer<'_>,
        _inter: &[CertificateDer<'_>],
        _name: &ServerName<'_>,
        _ocsp: &[u8],
        _now: UnixTime,
    ) -> std::result::Result<ServerCertVerified, Error> {
        if hex(&Sha256::digest(cert)) != self.0 {
            return Err(Error::General("fixture certificate pin mismatch".into()));
        }
        Ok(ServerCertVerified::assertion())
    }
    fn verify_tls12_signature(
        &self,
        msg: &[u8],
        cert: &CertificateDer<'_>,
        dss: &DigitallySignedStruct,
    ) -> std::result::Result<HandshakeSignatureValid, Error> {
        verify_tls12_signature(
            msg,
            cert,
            dss,
            &rustls::crypto::ring::default_provider().signature_verification_algorithms,
        )
    }
    fn verify_tls13_signature(
        &self,
        msg: &[u8],
        cert: &CertificateDer<'_>,
        dss: &DigitallySignedStruct,
    ) -> std::result::Result<HandshakeSignatureValid, Error> {
        verify_tls13_signature(
            msg,
            cert,
            dss,
            &rustls::crypto::ring::default_provider().signature_verification_algorithms,
        )
    }
    fn supported_verify_schemes(&self) -> Vec<SignatureScheme> {
        rustls::crypto::ring::default_provider()
            .signature_verification_algorithms
            .supported_schemes()
    }
}
pub fn tls_client(sock: TcpStream, pin: &str) -> Result<Socket> {
    ensure!(
        pin.len() == 64 && pin.bytes().all(|x| x.is_ascii_hexdigit()),
        "invalid TLS pin"
    );
    let cfg = ClientConfig::builder()
        .dangerous()
        .with_custom_certificate_verifier(Arc::new(Pin(pin.into())))
        .with_no_client_auth();
    Ok(BufReader::new(Box::new(StreamOwned::new(
        ClientConnection::new(Arc::new(cfg), ServerName::try_from("localhost")?)?,
        sock,
    ))))
}
pub fn tls_accept(sock: TcpStream, cfg: Arc<ServerConfig>) -> Result<Socket> {
    Ok(BufReader::new(Box::new(StreamOwned::new(
        ServerConnection::new(cfg)?,
        sock,
    ))))
}
pub fn header(reader: &mut impl BufRead) -> Result<(String, BTreeMap<String, String>)> {
    fn line(reader: &mut impl BufRead) -> Result<String> {
        let mut bytes = Vec::new();
        reader.take(4097).read_until(b'\n', &mut bytes)?;
        if !bytes.ends_with(b"\n") && bytes.len() < 4097 {
            return Err(std::io::Error::new(
                std::io::ErrorKind::UnexpectedEof,
                "incomplete HTTP header",
            )
            .into());
        }
        ensure!(
            bytes.ends_with(b"\r\n") && bytes.len() <= 4096,
            "invalid HTTP line"
        );
        bytes.truncate(bytes.len() - 2);
        Ok(String::from_utf8(bytes)?)
    }
    let first = line(reader)?;
    let mut fields = BTreeMap::new();
    for _ in 0..64 {
        let s = line(reader)?;
        if s.is_empty() {
            return Ok((first, fields));
        }
        let (key, val) = s.split_once(':').context("malformed HTTP header")?;
        ensure!(
            fields
                .insert(key.to_ascii_lowercase(), val.trim().into())
                .is_none(),
            "duplicate HTTP header"
        );
    }
    bail!("too many HTTP headers")
}
pub fn reply(sock: &mut Socket, code: u16, extra: &str) -> Result<()> {
    write!(
        sock.get_mut(),
        "HTTP/1.1 {code} Response\r\nContent-Length: 0\r\nConnection: close\r\n{extra}\r\n"
    )?;
    sock.get_mut().flush()?;
    Ok(())
}
pub fn accept_key(key: &str) -> String {
    STANDARD.encode(Sha1::digest(
        format!("{key}258EAFA5-E914-47DA-95CA-C5AB0DC85B11").as_bytes(),
    ))
}
pub fn request(
    addr: SocketAddr,
    method: &str,
    path: &str,
    extra: &str,
) -> Result<(u16, BTreeMap<String, String>)> {
    let mut sock = plain(connect(addr)?);
    let request = format!(
        "{method} {path} HTTP/1.0\r\nHost: {}\r\nContent-Length: 0\r\n{extra}\r\n",
        addr.ip()
    );
    sock.get_mut().write_all(request.as_bytes())?;
    let (status, fields) = header(&mut sock)?;
    Ok((
        status
            .split_whitespace()
            .nth(1)
            .context("missing HTTP status")?
            .parse()?,
        fields,
    ))
}
