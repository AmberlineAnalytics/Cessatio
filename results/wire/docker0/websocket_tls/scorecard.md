# Cessatio Scorecard — 2026-12-02T13:15:46.703688+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | websocket_tls | 30.78 | 29.91 | — | 0 | 131.95 | PASS |
| 2 | docker | hard | websocket_tls | 30.66 | 28.31 | — | 0 | 131.50 | PASS |
| 3 | docker | hard | websocket_tls | 30.61 | 26.59 | — | 0 | 131.79 | PASS |
| 4 | docker | hard | websocket_tls | 30.92 | 27.90 | — | 0 | 131.78 | PASS |
| 5 | docker | hard | websocket_tls | 20.55 | 19.44 | — | 0 | 121.50 | PASS |
| 6 | docker | hard | websocket_tls | 20.55 | 19.11 | — | 0 | 121.56 | PASS |
| 7 | docker | hard | websocket_tls | 30.67 | 27.38 | — | 0 | 131.65 | PASS |
| 8 | docker | hard | websocket_tls | 30.62 | 27.24 | — | 0 | 131.67 | PASS |
| 9 | docker | hard | websocket_tls | 30.59 | 26.88 | — | 0 | 131.65 | PASS |
| 10 | docker | hard | websocket_tls | 30.57 | 28.92 | — | 0 | 131.70 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | websocket_tls | zero observed | 0 application receipts, 2 wire packets, closure confirmed | n/a | n/a |
| 2 | websocket_tls | zero observed | 0 application receipts, 2 wire packets, closure confirmed | n/a | n/a |
| 3 | websocket_tls | zero observed | 0 application receipts, 2 wire packets, closure confirmed | n/a | n/a |
| 4 | websocket_tls | zero observed | 0 application receipts, 2 wire packets, closure confirmed | n/a | n/a |
| 5 | websocket_tls | zero observed | 0 application receipts, 2 wire packets, closure confirmed | n/a | n/a |
| 6 | websocket_tls | zero observed | 0 application receipts, 2 wire packets, closure confirmed | n/a | n/a |
| 7 | websocket_tls | zero observed | 0 application receipts, 2 wire packets, closure confirmed | n/a | n/a |
| 8 | websocket_tls | zero observed | 0 application receipts, 2 wire packets, closure confirmed | n/a | n/a |
| 9 | websocket_tls | zero observed | 0 application receipts, 2 wire packets, closure confirmed | n/a | n/a |
| 10 | websocket_tls | zero observed | 0 application receipts, 2 wire packets, closure confirmed | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 20.55 | 30.62 | 30.92 | 30.92 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 19.11 | 27.31 | 29.91 | 29.91 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 121.50 | 131.66 | 131.95 | 131.95 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
