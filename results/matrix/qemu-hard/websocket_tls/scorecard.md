# Cessatio Scorecard — 2026-12-02T13:07:24.278616+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | qemu | hard | websocket_tls | 30.28 | 0.00 | — | 0 | 100.70 | PASS |
| 2 | qemu | hard | websocket_tls | 30.24 | 0.00 | — | 0 | 100.62 | PASS |
| 3 | qemu | hard | websocket_tls | 30.24 | 0.00 | — | 0 | 100.69 | PASS |
| 4 | qemu | hard | websocket_tls | 30.25 | 0.00 | — | 0 | 100.61 | PASS |
| 5 | qemu | hard | websocket_tls | 30.24 | 0.00 | — | 0 | 100.66 | PASS |
| 6 | qemu | hard | websocket_tls | 30.25 | 0.00 | — | 0 | 100.67 | PASS |
| 7 | qemu | hard | websocket_tls | 30.28 | 0.00 | — | 0 | 100.72 | PASS |
| 8 | qemu | hard | websocket_tls | 30.29 | 0.00 | — | 0 | 100.77 | PASS |
| 9 | qemu | hard | websocket_tls | 30.27 | 0.00 | — | 0 | 100.74 | PASS |
| 10 | qemu | hard | websocket_tls | 30.25 | 0.00 | — | 0 | 100.70 | PASS |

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
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 30.24 | 30.25 | 30.29 | 30.29 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 100.61 | 100.69 | 100.77 | 100.77 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
