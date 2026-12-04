# Cessatio Scorecard — 2026-12-02T13:46:06.733819+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | firecracker | hard | websocket_tls | 30.31 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 2 | firecracker | hard | websocket_tls | 30.27 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 3 | firecracker | hard | websocket_tls | 30.28 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 4 | firecracker | hard | websocket_tls | 30.41 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 5 | firecracker | hard | websocket_tls | 30.29 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 6 | firecracker | hard | websocket_tls | 20.14 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 7 | firecracker | hard | websocket_tls | 30.28 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 8 | firecracker | hard | websocket_tls | 30.25 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 9 | firecracker | hard | websocket_tls | 30.28 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 10 | firecracker | hard | websocket_tls | 30.25 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 2 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 3 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 4 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 5 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 6 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 7 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 8 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 9 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 10 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| websocket_tls | 0/10 | t_kill_proc_ms | 10 | 20.14 | 30.28 | 30.41 | 30.41 |
| websocket_tls | 0/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| websocket_tls | 0/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 0/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| websocket_tls | 0/10 | t_verify_ms | 0 | — | — | — | — |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
