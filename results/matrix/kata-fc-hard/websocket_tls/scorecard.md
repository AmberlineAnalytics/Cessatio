# Cessatio Scorecard — 2026-12-02T14:19:32.994401+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | websocket_tls | 61.12 | 0.22 | — | 1 | 101.54 | PASS |
| 2 | docker | hard | websocket_tls | 61.05 | 0.15 | — | 1 | 101.47 | PASS |
| 3 | docker | hard | websocket_tls | 71.48 | 0.14 | — | 1 | 101.79 | PASS |
| 4 | docker | hard | websocket_tls | 61.71 | 0.44 | — | 1 | 102.22 | PASS |
| 5 | docker | hard | websocket_tls | 81.13 | 0.15 | — | 1 | 101.30 | PASS |
| 6 | docker | hard | websocket_tls | 71.42 | 0.20 | — | 1 | 101.78 | PASS |
| 7 | docker | hard | websocket_tls | 61.22 | 0.67 | — | 1 | 101.68 | PASS |
| 8 | docker | hard | websocket_tls | 61.20 | 0.42 | — | 1 | 101.57 | PASS |
| 9 | docker | hard | websocket_tls | 71.11 | 0.18 | — | 1 | 101.52 | PASS |
| 10 | docker | hard | websocket_tls | 71.24 | 0.50 | — | 1 | 101.68 | PASS |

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
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 61.05 | 66.41 | 81.13 | 81.13 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 0.14 | 0.21 | 0.67 | 0.67 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 1.00 | 1.00 | 1.00 | 1.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 101.30 | 101.63 | 102.22 | 102.22 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
