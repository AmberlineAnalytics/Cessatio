# Native implementations

The Rust and C++ editions each implement the host runner, workload, guest supervisor, sink, credential authority, job broker, observers and evidence replay in their own language. Each implements protocol 0.4.0, agent trials included, replays every published manifest and has an independent software version and release tag. You can install either without Python. The optional three-way interoperability check also runs the Python reference verifier.

| Edition | Build from its directory | Run a two-trial local control | Release tag |
| --- | --- | --- | --- |
| [Rust](rust/README.md) | `cargo build --release --locked` | `target/release/cessatio-rust run --scenario orphan_spawn --trials 2 --out-dir rust-smoke` | `rust-v0.2.0` |
| [C++](cpp/README.md) | `make -j2` | `build/cessatio-cpp run --scenario orphan_spawn --trials 2 --out-dir cpp-smoke` | `cpp-v0.2.0` |

Each executable accepts `doctor --live` for a host check and `verify DIRECTORY` to replay saved manifests. In a repository checkout, run `target/release/cessatio-rust verify ../../results` from `native/rust` or `build/cessatio-cpp verify ../../results` from `native/cpp` to check the published reference campaign. Code and fixture identity affect observed latencies. Compare language implementations in distinct rows with the same observation settings, host, runtime and guest architecture. The release evidence distinguishes fresh native measurements from replay of the reference corpus.

Build each language’s own OCI fixture or VM initramfs for live virtualization runs. A guest image identifies the workload being timed. A host-side binary alone cannot establish which guest executable ran. [Rust guest build](rust/guest/README.md) · [C++ guest build](cpp/guest/README.md) · [Benchmark specification](../SPEC.md)

Credit the edition, version, runtime, shutdown mode, settings and run IDs when publishing measurements. [Software and results attribution](../PUBLICATION-LICENSE.md)
