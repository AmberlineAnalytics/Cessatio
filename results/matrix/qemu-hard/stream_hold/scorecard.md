# Cessatio Scorecard — 2026-12-02T13:05:35.730138+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | qemu | hard | stream_hold | 30.28 | 0.00 | — | 0 | 100.72 | PASS |
| 2 | qemu | hard | stream_hold | 30.27 | 0.00 | — | 0 | 100.73 | PASS |
| 3 | qemu | hard | stream_hold | 30.24 | 0.00 | — | 0 | 100.70 | PASS |
| 4 | qemu | hard | stream_hold | 30.23 | 0.00 | — | 0 | 100.67 | PASS |
| 5 | qemu | hard | stream_hold | 30.27 | 0.00 | — | 0 | 100.73 | PASS |
| 6 | qemu | hard | stream_hold | 30.26 | 0.00 | — | 0 | 100.67 | PASS |
| 7 | qemu | hard | stream_hold | 30.26 | 0.00 | — | 0 | 100.68 | PASS |
| 8 | qemu | hard | stream_hold | 20.22 | 0.00 | — | 0 | 100.71 | PASS |
| 9 | qemu | hard | stream_hold | 30.25 | 0.00 | — | 0 | 100.73 | PASS |
| 10 | qemu | hard | stream_hold | 20.19 | 0.00 | — | 0 | 100.71 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 2 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 3 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 4 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 5 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 6 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 7 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 8 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 9 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 10 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| stream_hold | 10/10 | t_kill_proc_ms | 10 | 20.19 | 30.26 | 30.28 | 30.28 |
| stream_hold | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stream_hold | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_verify_ms | 10 | 100.67 | 100.71 | 100.73 | 100.73 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
