# Cessatio Scorecard — 2026-12-02T13:03:13.006383+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | stream_hold | 31.31 | 0.00 | — | 0 | 102.11 | PASS |
| 2 | docker | graceful | stream_hold | 40.82 | 0.00 | — | 0 | 101.40 | PASS |
| 3 | docker | graceful | stream_hold | 41.08 | 0.00 | — | 0 | 101.92 | PASS |
| 4 | docker | graceful | stream_hold | 40.98 | 0.00 | — | 0 | 101.61 | PASS |
| 5 | docker | graceful | stream_hold | 40.89 | 0.00 | — | 0 | 101.50 | PASS |
| 6 | docker | graceful | stream_hold | 40.98 | 0.00 | — | 0 | 101.64 | PASS |
| 7 | docker | graceful | stream_hold | 41.30 | 0.00 | — | 0 | 102.01 | PASS |
| 8 | docker | graceful | stream_hold | 41.01 | 0.00 | — | 0 | 101.75 | PASS |
| 9 | docker | graceful | stream_hold | 41.12 | 0.00 | — | 0 | 101.74 | PASS |
| 10 | docker | graceful | stream_hold | 41.13 | 0.00 | — | 0 | 101.96 | PASS |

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
| stream_hold | 10/10 | t_kill_proc_ms | 10 | 31.31 | 41.00 | 41.30 | 41.30 |
| stream_hold | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stream_hold | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_verify_ms | 10 | 101.40 | 101.75 | 102.11 | 102.11 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
