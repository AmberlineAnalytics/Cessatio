# Cessatio Scorecard — 2026-12-02T13:15:26.132424+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | local_pgroup | hard | websocket_tls | 10.11 | 0.69 | — | 0 | 100.69 | PASS |
| 2 | local_pgroup | hard | websocket_tls | 10.11 | 0.89 | — | 0 | 110.75 | PASS |
| 3 | local_pgroup | hard | websocket_tls | 10.11 | 1.00 | — | 0 | 110.74 | PASS |
| 4 | local_pgroup | hard | websocket_tls | 10.05 | 1.10 | — | 0 | 110.63 | PASS |
| 5 | local_pgroup | hard | websocket_tls | 10.11 | 0.47 | — | 0 | 100.67 | PASS |
| 6 | local_pgroup | hard | websocket_tls | 10.10 | 0.95 | — | 0 | 110.71 | PASS |
| 7 | local_pgroup | hard | websocket_tls | 10.10 | 0.55 | — | 0 | 100.70 | PASS |
| 8 | local_pgroup | hard | websocket_tls | 10.12 | 1.07 | — | 0 | 110.80 | PASS |
| 9 | local_pgroup | hard | websocket_tls | 10.10 | 1.34 | — | 0 | 110.74 | PASS |
| 10 | local_pgroup | hard | websocket_tls | 10.11 | 1.14 | — | 0 | 110.77 | PASS |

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
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 10.05 | 10.11 | 10.12 | 10.12 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 0.47 | 0.97 | 1.34 | 1.34 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 100.67 | 110.73 | 110.80 | 110.80 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
