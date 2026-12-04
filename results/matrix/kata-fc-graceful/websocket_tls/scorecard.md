# Cessatio Scorecard — 2026-12-02T14:24:10.933585+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | websocket_tls | 81.16 | 0.19 | — | 1 | 101.40 | PASS |
| 2 | docker | graceful | websocket_tls | 81.08 | 0.16 | — | 1 | 101.27 | PASS |
| 3 | docker | graceful | websocket_tls | 81.35 | 0.21 | — | 1 | 101.57 | PASS |
| 4 | docker | graceful | websocket_tls | 71.15 | 0.45 | — | 1 | 101.44 | PASS |
| 5 | docker | graceful | websocket_tls | 60.86 | 0.00 | — | 0 | 101.20 | PASS |
| 6 | docker | graceful | websocket_tls | 61.30 | 0.16 | — | 1 | 101.70 | PASS |
| 7 | docker | graceful | websocket_tls | 61.16 | 0.18 | — | 1 | 101.67 | PASS |
| 8 | docker | graceful | websocket_tls | 81.15 | 0.29 | — | 1 | 101.41 | PASS |
| 9 | docker | graceful | websocket_tls | 71.18 | 0.20 | — | 1 | 101.51 | PASS |
| 10 | docker | graceful | websocket_tls | 61.08 | 0.17 | — | 1 | 101.50 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 2 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 3 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 4 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 5 | websocket_tls | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 6 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 7 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 8 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 9 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 10 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 60.86 | 71.17 | 81.35 | 81.35 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.19 | 0.45 | 0.45 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 0.00 | 1.00 | 1.00 | 1.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 101.20 | 101.47 | 101.70 | 101.70 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
