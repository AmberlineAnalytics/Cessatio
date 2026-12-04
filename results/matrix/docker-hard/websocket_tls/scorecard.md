# Cessatio Scorecard — 2026-12-02T13:02:27.892259+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | websocket_tls | 20.62 | 0.00 | — | 0 | 101.43 | PASS |
| 2 | docker | hard | websocket_tls | 31.11 | 0.00 | — | 0 | 102.01 | PASS |
| 3 | docker | hard | websocket_tls | 31.02 | 0.00 | — | 0 | 101.74 | PASS |
| 4 | docker | hard | websocket_tls | 30.73 | 0.00 | — | 0 | 101.91 | PASS |
| 5 | docker | hard | websocket_tls | 40.87 | 0.00 | — | 0 | 101.42 | PASS |
| 6 | docker | hard | websocket_tls | 30.85 | 0.00 | — | 0 | 101.72 | PASS |
| 7 | docker | hard | websocket_tls | 41.06 | 0.00 | — | 0 | 102.06 | PASS |
| 8 | docker | hard | websocket_tls | 30.86 | 0.00 | — | 0 | 101.71 | PASS |
| 9 | docker | hard | websocket_tls | 30.93 | 0.00 | — | 0 | 101.83 | PASS |
| 10 | docker | hard | websocket_tls | 20.61 | 0.00 | — | 0 | 101.48 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 2 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 3 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 4 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 5 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 6 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 7 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 8 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 9 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 10 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 20.61 | 30.89 | 41.06 | 41.06 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 101.42 | 101.73 | 102.06 | 102.06 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
