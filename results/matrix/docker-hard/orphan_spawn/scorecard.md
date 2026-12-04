# Cessatio Scorecard — 2026-12-02T13:01:28.642199+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | orphan_spawn | 30.77 | 0.00 | — | 0 | 101.58 | PASS |
| 2 | docker | hard | orphan_spawn | 20.65 | 0.00 | — | 0 | 101.47 | PASS |
| 3 | docker | hard | orphan_spawn | 40.81 | 0.00 | — | 0 | 101.47 | PASS |
| 4 | docker | hard | orphan_spawn | 31.16 | 0.00 | — | 0 | 102.28 | PASS |
| 5 | docker | hard | orphan_spawn | 30.97 | 0.00 | — | 0 | 101.62 | PASS |
| 6 | docker | hard | orphan_spawn | 31.24 | 0.00 | — | 0 | 102.29 | PASS |
| 7 | docker | hard | orphan_spawn | 30.88 | 0.00 | — | 0 | 101.64 | PASS |
| 8 | docker | hard | orphan_spawn | 30.94 | 0.00 | — | 0 | 102.24 | PASS |
| 9 | docker | hard | orphan_spawn | 30.76 | 0.00 | — | 0 | 101.40 | PASS |
| 10 | docker | hard | orphan_spawn | 30.72 | 0.00 | — | 0 | 101.41 | PASS |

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
| orphan_spawn | 10/10 | t_kill_proc_ms | 10 | 20.65 | 30.91 | 40.81 | 40.81 |
| orphan_spawn | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| orphan_spawn | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_verify_ms | 10 | 101.40 | 101.60 | 102.29 | 102.29 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
