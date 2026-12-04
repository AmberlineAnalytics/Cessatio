# Cessatio Scorecard — 2026-12-02T14:07:20.665544+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | websocket_tls | 111.98 | 0.17 | — | 1 | 111.98 | PASS |
| 2 | docker | graceful | websocket_tls | 131.79 | 0.40 | — | 1 | 131.79 | PASS |
| 3 | docker | graceful | websocket_tls | 111.62 | 0.18 | — | 1 | 111.62 | PASS |
| 4 | docker | graceful | websocket_tls | 111.74 | 0.22 | — | 1 | 111.74 | PASS |
| 5 | docker | graceful | websocket_tls | 111.76 | 0.05 | — | 1 | 111.76 | PASS |
| 6 | docker | graceful | websocket_tls | 121.87 | 0.16 | — | 1 | 121.87 | PASS |
| 7 | docker | graceful | websocket_tls | 121.88 | 0.17 | — | 1 | 121.89 | PASS |
| 8 | docker | graceful | websocket_tls | 112.07 | 0.17 | — | 1 | 112.07 | PASS |
| 9 | docker | graceful | websocket_tls | 101.38 | 0.14 | — | 1 | 101.38 | PASS |
| 10 | docker | graceful | websocket_tls | 111.66 | 0.14 | — | 1 | 111.67 | PASS |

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
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 101.38 | 111.87 | 131.79 | 131.79 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 0.05 | 0.17 | 0.40 | 0.40 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 1.00 | 1.00 | 1.00 | 1.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 101.38 | 111.87 | 131.79 | 131.79 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
