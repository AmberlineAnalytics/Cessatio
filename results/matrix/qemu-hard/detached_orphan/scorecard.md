# Cessatio Scorecard — 2026-12-02T13:08:08.508154+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | qemu | hard | detached_orphan | 30.28 | 0.00 | — | 0 | 100.76 | PASS |
| 2 | qemu | hard | detached_orphan | 30.27 | 0.00 | — | 0 | 100.68 | PASS |
| 3 | qemu | hard | detached_orphan | 30.25 | 0.00 | — | 0 | 100.69 | PASS |
| 4 | qemu | hard | detached_orphan | 30.27 | 0.00 | — | 0 | 100.72 | PASS |
| 5 | qemu | hard | detached_orphan | 30.28 | 0.00 | — | 0 | 100.75 | PASS |
| 6 | qemu | hard | detached_orphan | 30.29 | 0.00 | — | 0 | 100.76 | PASS |
| 7 | qemu | hard | detached_orphan | 30.27 | 0.00 | — | 0 | 100.72 | PASS |
| 8 | qemu | hard | detached_orphan | 30.29 | 0.00 | — | 0 | 100.73 | PASS |
| 9 | qemu | hard | detached_orphan | 30.27 | 0.00 | — | 0 | 100.74 | PASS |
| 10 | qemu | hard | detached_orphan | 30.24 | 0.00 | — | 0 | 100.72 | PASS |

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
| detached_orphan | 10/10 | t_kill_proc_ms | 10 | 30.24 | 30.27 | 30.29 | 30.29 |
| detached_orphan | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| detached_orphan | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_verify_ms | 10 | 100.68 | 100.73 | 100.76 | 100.76 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
