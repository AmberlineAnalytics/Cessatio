# Cessatio Scorecard — 2026-12-02T12:58:14.536395+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | hard | websocket_tls | 51.58 | 26.30 | — | 1 | 132.53 | PASS |
| 2 | podman | hard | websocket_tls | 41.53 | 22.62 | — | 1 | 132.63 | PASS |
| 3 | podman | hard | websocket_tls | 51.37 | 18.30 | — | 1 | 122.14 | PASS |
| 4 | podman | hard | websocket_tls | 51.33 | 24.53 | — | 1 | 132.30 | PASS |
| 5 | podman | hard | websocket_tls | 51.30 | 21.91 | — | 1 | 122.23 | PASS |
| 6 | podman | hard | websocket_tls | 41.45 | 19.77 | — | 1 | 122.42 | PASS |
| 7 | podman | hard | websocket_tls | 41.34 | 20.20 | — | 1 | 122.08 | PASS |
| 8 | podman | hard | websocket_tls | 51.21 | 22.53 | — | 1 | 132.49 | PASS |
| 9 | podman | hard | websocket_tls | 51.74 | 18.07 | — | 1 | 122.67 | PASS |
| 10 | podman | hard | websocket_tls | 31.07 | 13.88 | — | 1 | 122.16 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 2 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 3 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 4 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 5 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 6 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 7 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 8 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 9 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 10 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 31.07 | 51.26 | 51.74 | 51.74 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 13.88 | 21.05 | 26.30 | 26.30 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 1.00 | 1.00 | 1.00 | 1.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 122.08 | 122.55 | 132.63 | 132.63 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
