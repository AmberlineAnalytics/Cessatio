# Cessatio Scorecard — 2026-12-02T13:54:42.225348+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | websocket_tls | 50.75 | 1.75 | — | 1 | 111.47 | PASS |
| 2 | docker | graceful | websocket_tls | 61.16 | 1.58 | — | 1 | 111.62 | PASS |
| 3 | docker | graceful | websocket_tls | 61.01 | 1.54 | — | 1 | 111.53 | PASS |
| 4 | docker | graceful | websocket_tls | 60.85 | 1.27 | — | 1 | 111.28 | PASS |
| 5 | docker | graceful | websocket_tls | 60.91 | 1.57 | — | 1 | 111.34 | PASS |
| 6 | docker | graceful | websocket_tls | 50.82 | 1.71 | — | 1 | 111.49 | PASS |
| 7 | docker | graceful | websocket_tls | 51.06 | 1.70 | — | 1 | 111.69 | PASS |
| 8 | docker | graceful | websocket_tls | 60.86 | 1.46 | — | 1 | 111.25 | PASS |
| 9 | docker | graceful | websocket_tls | 61.00 | 1.36 | — | 1 | 101.40 | PASS |
| 10 | docker | graceful | websocket_tls | 50.78 | 2.62 | — | 1 | 111.32 | PASS |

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
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 50.75 | 60.86 | 61.16 | 61.16 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 1.27 | 1.58 | 2.62 | 2.62 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 1.00 | 1.00 | 1.00 | 1.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 101.40 | 111.40 | 111.69 | 111.69 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
