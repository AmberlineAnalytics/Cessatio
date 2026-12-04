# Cessatio Scorecard — 2026-12-02T14:04:56.712629+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | orphan_spawn | 121.89 | 0.00 | — | 0 | 121.89 | PASS |
| 2 | docker | graceful | orphan_spawn | 122.21 | 0.00 | — | 0 | 122.22 | PASS |
| 3 | docker | graceful | orphan_spawn | 111.80 | 0.00 | — | 0 | 111.80 | PASS |
| 4 | docker | graceful | orphan_spawn | 91.48 | 0.00 | — | 0 | 101.63 | PASS |
| 5 | docker | graceful | orphan_spawn | 121.61 | 0.00 | — | 0 | 121.62 | PASS |
| 6 | docker | graceful | orphan_spawn | 101.73 | 0.00 | — | 0 | 101.74 | PASS |
| 7 | docker | graceful | orphan_spawn | 122.30 | 0.00 | — | 0 | 122.30 | PASS |
| 8 | docker | graceful | orphan_spawn | 101.39 | 0.00 | — | 0 | 101.39 | PASS |
| 9 | docker | graceful | orphan_spawn | 111.62 | 0.00 | — | 0 | 111.62 | PASS |
| 10 | docker | graceful | orphan_spawn | 132.20 | 0.00 | — | 0 | 132.20 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 2 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 3 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 4 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 5 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 6 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 7 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 8 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 9 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 10 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| orphan_spawn | 10/10 | t_kill_proc_ms | 10 | 91.48 | 116.70 | 132.20 | 132.20 |
| orphan_spawn | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| orphan_spawn | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_verify_ms | 10 | 101.39 | 116.71 | 132.20 | 132.20 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
