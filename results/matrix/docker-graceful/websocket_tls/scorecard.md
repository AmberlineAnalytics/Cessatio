# Cessatio Scorecard — 2026-12-02T13:04:27.349263+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | websocket_tls | 40.91 | 0.00 | — | 0 | 101.40 | PASS |
| 2 | docker | graceful | websocket_tls | 40.95 | 0.00 | — | 0 | 101.59 | PASS |
| 3 | docker | graceful | websocket_tls | 40.88 | 0.00 | — | 0 | 101.60 | PASS |
| 4 | docker | graceful | websocket_tls | 41.35 | 0.00 | — | 0 | 102.17 | PASS |
| 5 | docker | graceful | websocket_tls | 40.84 | 0.00 | — | 0 | 101.32 | PASS |
| 6 | docker | graceful | websocket_tls | 31.30 | 0.00 | — | 0 | 102.05 | PASS |
| 7 | docker | graceful | websocket_tls | 40.82 | 0.00 | — | 0 | 101.50 | PASS |
| 8 | docker | graceful | websocket_tls | 41.15 | 0.00 | — | 0 | 101.67 | PASS |
| 9 | docker | graceful | websocket_tls | 40.89 | 0.00 | — | 0 | 101.43 | PASS |
| 10 | docker | graceful | websocket_tls | 30.95 | 0.00 | — | 0 | 101.91 | PASS |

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
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 30.95 | 40.88 | 41.35 | 41.35 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 101.32 | 101.59 | 102.17 | 102.17 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
