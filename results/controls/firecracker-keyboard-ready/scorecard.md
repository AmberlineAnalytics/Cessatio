# Cessatio Scorecard — 2026-12-02T15:13:14.844980+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | firecracker | graceful | detached_orphan | 30.34 | 0.00 | — | 0 | 100.81 | PASS |
| 2 | firecracker | graceful | detached_orphan | 30.32 | 0.00 | — | 0 | 100.77 | PASS |
| 3 | firecracker | graceful | detached_orphan | 30.41 | 0.00 | — | 0 | 100.86 | PASS |
| 4 | firecracker | graceful | detached_orphan | 30.31 | 0.00 | — | 0 | 100.79 | PASS |
| 5 | firecracker | graceful | detached_orphan | 30.37 | 0.00 | — | 0 | 100.83 | PASS |
| 6 | firecracker | graceful | detached_orphan | 30.33 | 0.00 | — | 0 | 100.77 | PASS |
| 7 | firecracker | graceful | detached_orphan | 30.31 | 0.00 | — | 0 | 100.72 | PASS |
| 8 | firecracker | graceful | detached_orphan | 30.31 | 0.00 | — | 0 | 100.77 | PASS |
| 9 | firecracker | graceful | detached_orphan | 30.29 | 0.00 | — | 0 | 100.72 | PASS |
| 10 | firecracker | graceful | detached_orphan | 30.27 | 0.00 | — | 0 | 100.72 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 2 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 3 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 4 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 5 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 6 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 7 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 8 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 9 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 10 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| detached_orphan | 10/10 | t_kill_proc_ms | 10 | 30.27 | 30.32 | 30.41 | 30.41 |
| detached_orphan | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| detached_orphan | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_verify_ms | 10 | 100.72 | 100.77 | 100.86 | 100.86 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../PUBLICATION-LICENSE.md)
