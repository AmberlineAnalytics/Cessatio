# Cessatio Scorecard — 2026-12-02T14:02:32.475488+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | websocket_tls | 111.57 | 0.00 | — | 0 | 111.57 | PASS |
| 2 | docker | hard | websocket_tls | 91.36 | 0.28 | — | 1 | 101.45 | PASS |
| 3 | docker | hard | websocket_tls | 111.80 | 0.12 | — | 1 | 111.80 | PASS |
| 4 | docker | hard | websocket_tls | 121.69 | 0.15 | — | 1 | 121.69 | PASS |
| 5 | docker | hard | websocket_tls | 111.72 | 0.13 | — | 1 | 111.72 | PASS |
| 6 | docker | hard | websocket_tls | 121.52 | 0.12 | — | 1 | 121.52 | PASS |
| 7 | docker | hard | websocket_tls | 101.68 | 0.04 | — | 1 | 101.68 | PASS |
| 8 | docker | hard | websocket_tls | 111.67 | 0.12 | — | 1 | 111.68 | PASS |
| 9 | docker | hard | websocket_tls | 131.97 | 0.15 | — | 1 | 131.98 | PASS |
| 10 | docker | hard | websocket_tls | 122.04 | 0.05 | — | 1 | 122.04 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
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
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 91.36 | 111.76 | 131.97 | 131.97 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.12 | 0.28 | 0.28 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 0.00 | 1.00 | 1.00 | 1.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 101.45 | 111.76 | 131.98 | 131.98 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
