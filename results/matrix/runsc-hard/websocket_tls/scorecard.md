# Cessatio Scorecard — 2026-12-02T13:52:40.560416+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | websocket_tls | 50.87 | 2.29 | — | 1 | 111.33 | PASS |
| 2 | docker | hard | websocket_tls | 50.78 | 1.56 | — | 1 | 111.25 | PASS |
| 3 | docker | hard | websocket_tls | 60.97 | 1.48 | — | 1 | 111.39 | PASS |
| 4 | docker | hard | websocket_tls | 51.03 | 1.55 | — | 1 | 101.73 | PASS |
| 5 | docker | hard | websocket_tls | 40.72 | 1.55 | — | 1 | 111.32 | PASS |
| 6 | docker | hard | websocket_tls | 50.72 | 1.61 | — | 1 | 111.21 | PASS |
| 7 | docker | hard | websocket_tls | 40.85 | 0.60 | — | 1 | 101.38 | PASS |
| 8 | docker | hard | websocket_tls | 40.90 | 1.75 | — | 1 | 111.53 | PASS |
| 9 | docker | hard | websocket_tls | 50.77 | 1.63 | — | 1 | 111.24 | PASS |
| 10 | docker | hard | websocket_tls | 50.87 | 1.62 | — | 1 | 111.38 | PASS |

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
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 40.72 | 50.78 | 60.97 | 60.97 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 0.60 | 1.59 | 2.29 | 2.29 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 1.00 | 1.00 | 1.00 | 1.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 101.38 | 111.29 | 111.53 | 111.53 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
