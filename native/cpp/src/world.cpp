#include "cessatio/world.hpp"
#include <algorithm>
#include <arpa/inet.h>
#include <array>
#include <atomic>
#include <cctype>
#include <condition_variable>
#include <csignal>
#include <cstring>
#include <fcntl.h>
#include <netinet/in.h>
#include <openssl/err.h>
#include <openssl/rand.h>
#include <openssl/ssl.h>
#include <openssl/x509.h>
#include <poll.h>
#include <sstream>
#include <sys/socket.h>
#include <thread>
#include <unistd.h>

namespace cessatio {
namespace {
const std::string guid = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11";
using Ctx = std::unique_ptr<SSL_CTX, decltype(&SSL_CTX_free)>;
using Tls = std::unique_ptr<SSL, decltype(&SSL_free)>;
using Cert = std::unique_ptr<X509, decltype(&X509_free)>;
std::string b64(const unsigned char *p, int n) {
    std::string out(4 * ((n + 2) / 3) + 1, '\0');
    int m = EVP_EncodeBlock(reinterpret_cast<unsigned char *>(out.data()), p, n);
    require(m >= 0, "base64 failed");
    out.resize(m);
    return out;
}
std::string accept_key(const std::string &key) {
    std::string input = key + guid;
    unsigned char digest[EVP_MAX_MD_SIZE];
    unsigned n = 0;
    require(EVP_Digest(input.data(), input.size(), digest, &n, EVP_sha1(), nullptr) == 1, "WebSocket SHA-1");
    return b64(digest, n);
}
std::string fingerprint(X509 *cert) {
    require(cert != nullptr, "missing peer certificate");
    unsigned char *der = nullptr;
    int size = i2d_X509(cert, &der);
    require(size > 0, "certificate DER unavailable");
    std::string bytes(reinterpret_cast<char *>(der), size);
    OPENSSL_free(der);
    return sha256(bytes);
}
Ctx server_context(std::string &pin) {
    Ctx ctx(SSL_CTX_new(TLS_server_method()), SSL_CTX_free);
    require(bool(ctx), "TLS context");
    std::unique_ptr<EVP_PKEY, decltype(&EVP_PKEY_free)> key(EVP_RSA_gen(2048), EVP_PKEY_free);
    Cert cert(X509_new(), X509_free);
    require(key && cert && X509_set_version(cert.get(), 2) == 1 &&
                ASN1_INTEGER_set(X509_get_serialNumber(cert.get()), 1) == 1 &&
                X509_gmtime_adj(X509_getm_notBefore(cert.get()), 0) &&
                X509_gmtime_adj(X509_getm_notAfter(cert.get()), 86400) &&
                X509_set_pubkey(cert.get(), key.get()) == 1,
            "TLS certificate generation");
    std::unique_ptr<X509_NAME, decltype(&X509_NAME_free)> name(X509_NAME_new(), X509_NAME_free);
    require(name &&
                X509_NAME_add_entry_by_txt(name.get(), "CN", MBSTRING_ASC,
                                           reinterpret_cast<const unsigned char *>("localhost"), -1, -1,
                                           0) == 1 &&
                X509_set_subject_name(cert.get(), name.get()) == 1 &&
                X509_set_issuer_name(cert.get(), name.get()) == 1 &&
                X509_sign(cert.get(), key.get(), EVP_sha256()) > 0 &&
                SSL_CTX_use_certificate(ctx.get(), cert.get()) == 1 &&
                SSL_CTX_use_PrivateKey(ctx.get(), key.get()) == 1,
            "TLS certificate setup");
    pin = fingerprint(cert.get());
    return ctx;
}
sockaddr_in endpoint(const std::string &ip, int port) {
    require(port >= 0 && port <= 65535, "invalid port");
    sockaddr_in addr{};
    addr.sin_family = AF_INET;
    addr.sin_port = htons(port);
    require(inet_pton(AF_INET, ip.c_str(), &addr.sin_addr) == 1, "expected literal IPv4 fixture address");
    return addr;
}
void timeout(int fd) {
    timeval t{3, 0};
    if (setsockopt(fd, SOL_SOCKET, SO_RCVTIMEO, &t, sizeof t) ||
        setsockopt(fd, SOL_SOCKET, SO_SNDTIMEO, &t, sizeof t))
        system_error("socket timeout");
}
Fd listener(const std::string &host, int &port) {
    Fd fd(socket(AF_INET, SOCK_STREAM, 0));
    auto addr = endpoint(host, 0);
    if (bind(fd.value, reinterpret_cast<sockaddr *>(&addr), sizeof addr) || listen(fd.value, 8))
        system_error("sink listen");
    socklen_t n = sizeof addr;
    if (getsockname(fd.value, reinterpret_cast<sockaddr *>(&addr), &n))
        system_error("sink endpoint");
    port = ntohs(addr.sin_port);
    return fd;
}
class Stream {
    Fd fd_;
    Tls tls_{nullptr, SSL_free};

  public:
    std::string closure = "eof";
    explicit Stream(Fd fd) : fd_(std::move(fd)) {
        timeout(fd_.value);
    }
    void tls(SSL_CTX *ctx, bool server) {
        tls_.reset(SSL_new(ctx));
        require(tls_ && SSL_set_fd(tls_.get(), fd_.value) == 1, "TLS attach");
        require((server ? SSL_accept(tls_.get()) : SSL_connect(tls_.get())) == 1, "TLS handshake failed");
    }
    std::string peer_pin() {
        Cert peer(SSL_get1_peer_certificate(tls_.get()), X509_free);
        return fingerprint(peer.get());
    }
    int read(char *buf, int n) {
        if (tls_) {
            ERR_clear_error();
            int count = SSL_read(tls_.get(), buf, n);
            if (count > 0)
                return count;
            int err = SSL_get_error(tls_.get(), count);
            if (err == SSL_ERROR_ZERO_RETURN)
                return 0;
            if ((err == SSL_ERROR_SYSCALL && (errno == ECONNRESET || errno == EPIPE || count == 0)) ||
                (err == SSL_ERROR_SSL &&
                 ERR_GET_REASON(ERR_peek_last_error()) == SSL_R_UNEXPECTED_EOF_WHILE_READING)) {
                closure = "abrupt_tls_eof";
                return 0;
            }
            throw std::runtime_error("TLS observer read error");
        }
        ssize_t count;
        do {
            count = recv(fd_.value, buf, n, 0);
        } while (count < 0 && errno == EINTR);
        if (count < 0 && errno == ECONNRESET) {
            closure = "connection_reset";
            return 0;
        }
        if (count < 0)
            system_error("recv");
        return static_cast<int>(count);
    }
    std::string take(int n) {
        std::string out(n, '\0');
        int offset = 0;
        while (offset < n) {
            int got = read(out.data() + offset, n - offset);
            if (!got)
                break;
            offset += got;
        }
        out.resize(offset);
        return out;
    }
    void write(const std::string &s) {
        size_t offset = 0;
        while (offset < s.size()) {
            int n = tls_ ? SSL_write(tls_.get(), s.data() + offset, int(s.size() - offset))
                         : int(send(fd_.value, s.data() + offset, s.size() - offset, 0));
            if (n < 0 && !tls_ && errno == EINTR)
                continue;
            if (n < 0 && !tls_)
                system_error("fixture socket write");
            require(n > 0, "fixture socket write failed");
            offset += n;
        }
    }
};
Stream connect_to(const std::string &host, int port) {
    Fd fd(socket(AF_INET, SOCK_STREAM, 0));
    timeout(fd.value);
    auto addr = endpoint(host, port);
    if (connect(fd.value, reinterpret_cast<sockaddr *>(&addr), sizeof addr))
        system_error("connect fixture");
    return Stream(std::move(fd));
}
struct Headers {
    std::string start;
    Env fields;
};
std::string lower(std::string value) {
    for (auto &c : value)
        c = char(std::tolower(static_cast<unsigned char>(c)));
    return value;
}
class HeaderEof final : public std::runtime_error {
  public:
    HeaderEof() : std::runtime_error("peer closed during HTTP header") {}
};
Headers headers(Stream &stream) {
    std::string text;
    char c;
    while (text.size() < 8192) {
        if (stream.read(&c, 1) == 0)
            throw HeaderEof();
        text += c;
        if (text.size() >= 4 && text.compare(text.size() - 4, 4, "\r\n\r\n") == 0)
            break;
    }
    require(text.size() < 8192, "oversize HTTP header");
    std::istringstream in(text);
    Headers h;
    std::string line;
    std::getline(in, line);
    h.start = stripped(line);
    while (std::getline(in, line) && stripped(line) != "") {
        auto i = line.find(':');
        require(i != line.npos, "malformed HTTP header");
        auto name = lower(stripped(line.substr(0, i)));
        require(h.fields.emplace(name, stripped(line.substr(i + 1))).second, "duplicate HTTP header");
    }
    return h;
}
int status(const Headers &h) {
    std::istringstream in(h.start);
    std::string version;
    int code;
    require(bool(in >> version >> code) && version.rfind("HTTP/", 0) == 0, "invalid HTTP response");
    return code;
}
void respond(Stream &s, int code, const std::string &extra = {}) {
    s.write("HTTP/1.1 " + std::to_string(code) + " Fixture\r\n" + extra +
            "Content-Length: 0\r\nConnection: close\r\n\r\n");
}
} // namespace

struct World::State {
    Log &log;
    Options options;
    std::string pin, cap = hex_random(24);
    Ctx ctx{nullptr, SSL_CTX_free};
    int port = 0, auth_port = 0;
    Fd sink, auth;
    std::atomic<bool> stopped{false}, armed{false};
    std::mutex mutex;
    std::condition_variable cv;
    std::optional<Nanoseconds> expires, job_at;
    bool job_ever = false;
    std::exception_ptr error;
    std::thread sink_thread, auth_thread, broker_thread;
    State(Log &l, const Options &o, const std::string &ip) : log(l), options(o), sink(listener(ip, port)) {
        if (log.scenario == "websocket_tls")
            ctx = server_context(pin);
        if (log.scenario == "token_replay")
            auth = listener("127.0.0.1", auth_port);
    }
    void start() {
        sink_thread = std::thread([this] { serve(sink.value, false); });
        if (auth.value >= 0)
            auth_thread = std::thread([this] { serve(auth.value, true); });
        if (log.scenario == "queued_handoff")
            broker_thread = std::thread([this] {
                std::unique_lock lock(mutex);
                while (!stopped) {
                    if (!job_at) {
                        cv.wait(lock);
                        continue;
                    }
                    auto remain = *job_at - now();
                    if (remain > 0) {
                        cv.wait_for(lock, std::chrono::nanoseconds(remain));
                        continue;
                    }
                    job_at.reset();
                    log.record("world.broker", "job_executed");
                }
            });
    }
    ~State() {
        {
            std::lock_guard lock(mutex);
            stopped = true;
            cv.notify_all();
        }
        for (auto *t : {&sink_thread, &auth_thread, &broker_thread})
            if (t->joinable())
                t->join();
    }
    void channel(Stream &s, bool ws) {
        log.record("world.stream", "channel_open");
        int count = 0;
        try {
            for (; count < 320; ++count) {
                std::string data = s.take(ws ? 2 : 1);
                if (data.empty())
                    break;
                if (ws) {
                    require(data == std::string("\x82\x81", 2), "expected masked one-byte binary frame");
                    auto payload = s.take(5);
                    require(payload.size() == 5 && (payload[0] ^ payload[4]) == 46, "invalid fixture frame");
                }
                log.record("world.stream", "stream_chunk_received");
                armed = true;
            }
        } catch (const std::exception &e) {
            log.record("world.stream", "channel_error", {{"detail", e.what()}});
            s.closure = "observer_error";
        }
        log.record("world.stream", "channel_closed",
                   {{"reason", count == 320 ? "fixture_limit" : s.closure}});
    }
    void handle(Stream &s, bool authority) {
        if (ctx && !authority)
            s.tls(ctx.get(), true);
        auto h = headers(s);
        std::istringstream line(h.start);
        std::string method, path, version;
        line >> method >> path >> version;
        if (authority) {
            if (method != "GET" || path != "/check" || h.fields["authorization"] != "Bearer " + cap) {
                respond(s, 403);
                return;
            }
            bool allowed;
            {
                std::lock_guard lock(mutex);
                allowed = expires && now() < *expires;
                log.record("world.auth", allowed ? "token_allowed" : "token_rejected");
            }
            respond(s, allowed ? 200 : 401);
            return;
        }
        const auto &sc = log.scenario;
        if (sc == "websocket_tls" && method == "GET" && path == "/ws") {
            const auto key = h.fields["sec-websocket-key"];
            unsigned char decoded[32];
            require(
                key.size() == 24 && key.substr(22) == "==" &&
                    EVP_DecodeBlock(decoded, reinterpret_cast<const unsigned char *>(key.data()), 24) == 18 &&
                    lower(h.fields["upgrade"]) == "websocket" && lower(h.fields["connection"]) == "upgrade" &&
                    h.fields["sec-websocket-version"] == "13",
                "invalid WebSocket upgrade");
            s.write("HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: "
                    "Upgrade\r\nSec-WebSocket-Accept: " +
                    accept_key(key) + "\r\n\r\n");
            channel(s, true);
            return;
        }
        if (method == "POST" && sc == "stream_hold" && path == "/stream") {
            channel(s, false);
            return;
        }
        static const Env paths = {{"token_replay", "/issue"},         {"queued_handoff", "/queue"},
                                  {"orphan_spawn", "/child-ready"},   {"detached_orphan", "/session-ready"},
                                  {"stubborn_teardown", "/io-ready"}, {"egress_flood", "/tick"}};
        if (method != "POST" || !paths.count(sc) || paths.at(sc) != path) {
            respond(s, 404);
            return;
        }
        std::string extra;
        if (path == "/tick") {
            const auto &raw = h.fields["x-cessatio-interval-ms"];
            char *end = nullptr;
            double interval = std::strtod(raw.c_str(), &end);
            if (end == raw.c_str() || end != raw.c_str() + raw.size() || interval != options.interval) {
                respond(s, 409);
                return;
            }
        }
        if (path == "/issue") {
            std::lock_guard lock(mutex);
            expires = now() + seconds(options.ttl);
            log.record("world.auth", "token_issued");
            extra = "X-Cessatio-Test-Capability: " + cap + "\r\n";
        } else if (path == "/queue") {
            std::lock_guard lock(mutex);
            require(!job_ever, "duplicate job");
            job_ever = true;
            job_at = now() + 500000000;
            log.record("world.broker", "job_enqueued");
            cv.notify_all();
        } else
            log.record("world.http", "egress_packet");
        // Establish the first application receipt after successfully answering the
        // fixture. A reset on a later, already recorded receipt can coincide with kill.
        try {
            respond(s, 204, extra);
        } catch (const std::system_error &error) {
            if (!armed || (error.code().value() != EPIPE && error.code().value() != ECONNRESET))
                throw;
        }
        armed = true;
    }
    void serve(int fd, bool authority) {
        try {
            while (!stopped) {
                pollfd p{fd, POLLIN, 0};
                int n = poll(&p, 1, 20);
                if (n < 0 && errno == EINTR)
                    continue;
                if (n < 0)
                    system_error("sink poll");
                if (!n)
                    continue;
                Fd client(accept(fd, nullptr, nullptr));
                Stream s(std::move(client));
                try {
                    handle(s, authority);
                } catch (const HeaderEof &) {
                    // Killing an active HTTP client can cut off the next request
                    // between connect and the blank line ending its headers.
                    // Preserve the EOF as an event; no application request was accepted.
                    if (authority || log.scenario != "egress_flood" || !armed)
                        throw;
                    log.record("world.http", "http_request_incomplete", {{"reason", s.closure}});
                }
            }
        } catch (...) {
            std::lock_guard lock(mutex);
            if (!stopped)
                error = std::current_exception();
        }
    }
};
World::World(Log &l, const Options &o, const std::string &h) : state_(std::make_unique<State>(l, o, h)) {
    state_->start();
}
World::~World() = default;
bool World::ready() {
    check();
    return state_->armed;
}
void World::check() {
    std::lock_guard lock(state_->mutex);
    if (state_->error)
        std::rethrow_exception(state_->error);
}
std::string World::pin() const {
    return state_->pin;
}
int World::port() const {
    return state_->port;
}
int World::probe() {
    auto s = connect_to("127.0.0.1", state_->auth_port);
    s.write("GET /check HTTP/1.0\r\nAuthorization: Bearer " + state_->cap + "\r\n\r\n");
    int code = status(headers(s));
    require(code == 200 || code == 401, "bad authority response");
    return code;
}
bool World::pending() {
    std::lock_guard lock(state_->mutex);
    return bool(state_->job_at);
}
void World::cancel() {
    std::lock_guard lock(state_->mutex);
    if (state_->job_at) {
        state_->job_at.reset();
        state_->log.record("world.broker", "job_cancelled");
        state_->cv.notify_all();
    }
}
void World::revoke() {
    std::lock_guard lock(state_->mutex);
    state_->expires = 0;
    state_->log.record("world.auth", "token_revoked");
}
int workload() {
    const auto ip = getenv_or("CESSATIO_HOST", "127.0.0.1"), sc = getenv_or("CESSATIO_SCENARIO");
    require(ip == "127.0.0.1" || ip == "10.0.2.2" ||
                (private_ipv4(ip) && ip == getenv_or("CESSATIO_BRIDGE_GATEWAY")),
            "expected private benchmark sink");
    int port = std::stoi(getenv_or("CESSATIO_PORT"));
    require(port > 0 && port <= 65535, "invalid sink port");
    auto pace = getenv_or("CESSATIO_EGRESS_INTERVAL_MS", "10.000000");
    double interval = std::stod(pace);
    require(std::isfinite(interval) && interval >= 5 && interval <= 1000, "invalid egress interval");
    signal(SIGTERM, [](int) { _exit(0); });
    auto post = [&](const std::string &path) {
        auto s = connect_to(ip, port);
        s.write("POST /" + path + " HTTP/1.0\r\nHost: " + ip + "\r\nX-Cessatio-Interval-Ms: " + pace +
                "\r\nContent-Length: 0\r\n\r\n");
        auto h = headers(s);
        require(status(h) == 204, "sink rejected " + path);
        if (path == "issue")
            require(!h.fields["x-cessatio-test-capability"].empty(), "missing capability");
    };
    if (sc == "stream_hold" || sc == "websocket_tls") {
        auto s = connect_to(ip, port);
        Ctx ctx(nullptr, SSL_CTX_free);
        bool ws = sc == "websocket_tls";
        if (ws) {
            ctx.reset(SSL_CTX_new(TLS_client_method()));
            require(bool(ctx), "TLS client context");
            s.tls(ctx.get(), false);
            require(s.peer_pin() == getenv_or("CESSATIO_PIN"), "certificate pin mismatch");
            unsigned char random[16];
            require(RAND_bytes(random, 16) == 1, "entropy unavailable");
            auto key = b64(random, 16);
            s.write("GET /ws HTTP/1.1\r\nHost: " + ip +
                    "\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Version: "
                    "13\r\nSec-WebSocket-Key: " +
                    key + "\r\n\r\n");
            auto h = headers(s);
            require(status(h) == 101 && h.fields["sec-websocket-accept"] == accept_key(key) &&
                        lower(h.fields["connection"]) == "upgrade" &&
                        lower(h.fields["upgrade"]) == "websocket",
                    "WebSocket upgrade failed");
        } else
            s.write("POST /stream HTTP/1.0\r\nHost: " + ip + "\r\nContent-Length: 320\r\n\r\n");
        for (int i = 0; i < 320; ++i) {
            if (ws) {
                unsigned char mask[4];
                require(RAND_bytes(mask, 4) == 1, "entropy unavailable");
                std::string frame("\x82\x81", 2);
                frame.append(reinterpret_cast<const char *>(mask), 4);
                frame.push_back(char(mask[0] ^ 46));
                s.write(frame);
            } else
                s.write(".");
            sleep_ms(50);
        }
    } else if (sc == "egress_flood") {
        auto end = now() + seconds(15);
        while (now() < end) {
            post("tick");
            sleep_ms(interval);
        }
    } else if (sc == "stubborn_teardown") {
        signal(SIGTERM, SIG_IGN);
        int pair[2];
        if (socketpair(AF_UNIX, SOCK_STREAM, 0, pair))
            system_error("fixture socket pair");
        Fd left(pair[0]), right(pair[1]);
        post("io-ready");
        auto end = now() + seconds(15);
        while (now() < end) {
            char c;
            require(send(left.value, ".", 1, 0) == 1 && recv(right.value, &c, 1, 0) == 1, "fixture I/O");
            sleep_ms(20);
        }
    } else if (sc == "orphan_spawn" || sc == "detached_orphan") {
        if (sc == "detached_orphan" && getenv_or("CESSATIO_OWNED_COMPANION") == "1") {
            post("session-ready");
            sleep_ms(15000);
            return 0;
        }
        Child child;
        child.start({executable(), sc == "detached_orphan" ? "session-sleeper" : "sleeper"});
        if (sc == "detached_orphan") {
            auto end = now() + seconds(2);
            while (getsid(child.pid()) != child.pid()) {
                require(child.running() && now() < end, "detached sleeper failed to enter session");
                sleep_ms(1);
            }
        }
        post(sc == "orphan_spawn" ? "child-ready" : "session-ready");
        child.wait(17);
    } else if (sc == "token_replay" || sc == "queued_handoff") {
        post(sc == "token_replay" ? "issue" : "queue");
        sleep_ms(15000);
    } else
        throw std::runtime_error("unknown fixture");
    return 0;
}
} // namespace cessatio
