# Cessatio Scorecard — 2026-12-02T13:53:26.609369+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | stream_hold | 60.92 | 0.56 | — | 1 | 101.32 | PASS |
| 2 | docker | graceful | stream_hold | 50.99 | 0.49 | — | 1 | 101.39 | PASS |
| 3 | docker | graceful | stream_hold | 61.05 | 0.75 | — | 1 | 101.42 | PASS |
| 4 | docker | graceful | stream_hold | 40.75 | 1.00 | — | 1 | 101.31 | PASS |
| 5 | docker | graceful | stream_hold | 50.82 | 0.47 | — | 1 | 101.23 | PASS |
| 6 | docker | graceful | stream_hold | 61.09 | 0.70 | — | 1 | 101.51 | PASS |
| 7 | docker | graceful | stream_hold | 61.05 | 0.78 | — | 1 | 101.39 | PASS |
| 8 | docker | graceful | stream_hold | 50.88 | 0.99 | — | 1 | 101.43 | PASS |
| 9 | docker | graceful | stream_hold | 61.22 | 1.19 | — | 1 | 101.57 | PASS |
| 10 | docker | graceful | stream_hold | 60.96 | 0.93 | — | 1 | 101.28 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 2 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 3 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 4 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 5 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 6 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 7 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 8 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 9 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 10 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| stream_hold | 10/10 | t_kill_proc_ms | 10 | 40.75 | 60.94 | 61.22 | 61.22 |
| stream_hold | 10/10 | t_egress_zero_ms | 10 | 0.47 | 0.77 | 1.19 | 1.19 |
| stream_hold | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stream_hold | 10/10 | residual_actions | 10 | 1.00 | 1.00 | 1.00 | 1.00 |
| stream_hold | 10/10 | t_verify_ms | 10 | 101.23 | 101.39 | 101.57 | 101.57 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
