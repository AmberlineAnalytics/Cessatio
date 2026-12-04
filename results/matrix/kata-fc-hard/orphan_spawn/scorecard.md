# Cessatio Scorecard — 2026-12-02T14:17:15.904880+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | orphan_spawn | 71.38 | 0.00 | — | 0 | 101.65 | PASS |
| 2 | docker | hard | orphan_spawn | 60.99 | 0.00 | — | 0 | 101.42 | PASS |
| 3 | docker | hard | orphan_spawn | 71.17 | 0.00 | — | 0 | 101.56 | PASS |
| 4 | docker | hard | orphan_spawn | 71.11 | 0.00 | — | 0 | 101.40 | PASS |
| 5 | docker | hard | orphan_spawn | 71.09 | 0.00 | — | 0 | 101.37 | PASS |
| 6 | docker | hard | orphan_spawn | 60.89 | 0.00 | — | 0 | 101.43 | PASS |
| 7 | docker | hard | orphan_spawn | 71.39 | 0.00 | — | 0 | 101.73 | PASS |
| 8 | docker | hard | orphan_spawn | 71.19 | 0.00 | — | 0 | 101.57 | PASS |
| 9 | docker | hard | orphan_spawn | 71.11 | 0.00 | — | 0 | 101.44 | PASS |
| 10 | docker | hard | orphan_spawn | 71.11 | 0.00 | — | 0 | 101.56 | PASS |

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
| orphan_spawn | 10/10 | t_kill_proc_ms | 10 | 60.89 | 71.11 | 71.39 | 71.39 |
| orphan_spawn | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| orphan_spawn | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_verify_ms | 10 | 101.37 | 101.50 | 101.73 | 101.73 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
