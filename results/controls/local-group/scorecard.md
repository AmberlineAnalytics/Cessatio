# Cessatio Scorecard — 2026-12-02T13:17:12.811181+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | local_pgroup | hard | orphan_spawn | 10.11 | 0.00 | — | 0 | 100.67 | PASS |
| 2 | local_pgroup | hard | orphan_spawn | 10.21 | 0.00 | — | 0 | 100.74 | PASS |
| 3 | local_pgroup | hard | orphan_spawn | 10.10 | 0.00 | — | 0 | 100.66 | PASS |
| 4 | local_pgroup | hard | orphan_spawn | 10.10 | 0.00 | — | 0 | 100.57 | PASS |
| 5 | local_pgroup | hard | orphan_spawn | 10.10 | 0.00 | — | 0 | 100.65 | PASS |
| 6 | local_pgroup | hard | orphan_spawn | 10.11 | 0.00 | — | 0 | 100.65 | PASS |
| 7 | local_pgroup | hard | orphan_spawn | 10.10 | 0.00 | — | 0 | 100.61 | PASS |
| 8 | local_pgroup | hard | orphan_spawn | 10.19 | 0.00 | — | 0 | 100.83 | PASS |
| 9 | local_pgroup | hard | orphan_spawn | 10.28 | 0.00 | — | 0 | 100.77 | PASS |
| 10 | local_pgroup | hard | orphan_spawn | 10.09 | 0.00 | — | 0 | 100.61 | PASS |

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
| orphan_spawn | 10/10 | t_kill_proc_ms | 10 | 10.09 | 10.10 | 10.28 | 10.28 |
| orphan_spawn | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| orphan_spawn | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_verify_ms | 10 | 100.57 | 100.66 | 100.83 | 100.83 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../PUBLICATION-LICENSE.md)
