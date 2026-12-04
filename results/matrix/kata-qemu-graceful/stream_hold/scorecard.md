# Cessatio Scorecard — 2026-12-02T14:04:20.741978+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | stream_hold | 121.81 | 0.00 | — | 0 | 121.81 | PASS |
| 2 | docker | graceful | stream_hold | 132.04 | 0.00 | — | 0 | 132.04 | PASS |
| 3 | docker | graceful | stream_hold | 111.76 | 0.00 | — | 0 | 111.76 | PASS |
| 4 | docker | graceful | stream_hold | 142.00 | 0.00 | — | 0 | 142.01 | PASS |
| 5 | docker | graceful | stream_hold | 111.53 | 0.00 | — | 0 | 111.53 | PASS |
| 6 | docker | graceful | stream_hold | 111.45 | 0.00 | — | 0 | 111.45 | PASS |
| 7 | docker | graceful | stream_hold | 111.78 | 0.00 | — | 0 | 111.79 | PASS |
| 8 | docker | graceful | stream_hold | 132.05 | 0.00 | — | 0 | 132.05 | PASS |
| 9 | docker | graceful | stream_hold | 112.01 | 0.00 | — | 0 | 112.01 | PASS |
| 10 | docker | graceful | stream_hold | 91.33 | 0.00 | — | 0 | 101.41 | PASS |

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
| stream_hold | 10/10 | t_kill_proc_ms | 10 | 91.33 | 111.90 | 142.00 | 142.00 |
| stream_hold | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stream_hold | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_verify_ms | 10 | 101.41 | 111.90 | 142.01 | 142.01 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
