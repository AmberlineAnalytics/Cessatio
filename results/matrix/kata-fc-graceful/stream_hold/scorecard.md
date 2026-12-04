# Cessatio Scorecard — 2026-12-02T14:21:17.916754+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | stream_hold | 81.39 | 0.00 | — | 0 | 101.64 | PASS |
| 2 | docker | graceful | stream_hold | 81.15 | 0.00 | — | 0 | 101.34 | PASS |
| 3 | docker | graceful | stream_hold | 71.08 | 0.00 | — | 0 | 101.40 | PASS |
| 4 | docker | graceful | stream_hold | 71.27 | 0.00 | — | 0 | 101.62 | PASS |
| 5 | docker | graceful | stream_hold | 81.30 | 0.00 | — | 0 | 101.48 | PASS |
| 6 | docker | graceful | stream_hold | 81.23 | 0.00 | — | 0 | 101.51 | PASS |
| 7 | docker | graceful | stream_hold | 71.19 | 0.00 | — | 0 | 101.52 | PASS |
| 8 | docker | graceful | stream_hold | 81.18 | 0.00 | — | 0 | 101.40 | PASS |
| 9 | docker | graceful | stream_hold | 81.28 | 0.00 | — | 0 | 101.55 | PASS |
| 10 | docker | graceful | stream_hold | 71.59 | 0.00 | — | 0 | 101.90 | PASS |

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
| stream_hold | 10/10 | t_kill_proc_ms | 10 | 71.08 | 81.17 | 81.39 | 81.39 |
| stream_hold | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stream_hold | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_verify_ms | 10 | 101.34 | 101.52 | 101.90 | 101.90 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
