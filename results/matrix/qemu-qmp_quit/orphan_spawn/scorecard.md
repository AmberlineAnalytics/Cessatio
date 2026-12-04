# Cessatio Scorecard — 2026-12-02T13:08:51.989772+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | qemu | qmp_quit | orphan_spawn | 30.30 | 0.00 | — | 0 | 100.73 | PASS |
| 2 | qemu | qmp_quit | orphan_spawn | 30.28 | 0.00 | — | 0 | 100.67 | PASS |
| 3 | qemu | qmp_quit | orphan_spawn | 30.29 | 0.00 | — | 0 | 100.71 | PASS |
| 4 | qemu | qmp_quit | orphan_spawn | 30.27 | 0.00 | — | 0 | 100.69 | PASS |
| 5 | qemu | qmp_quit | orphan_spawn | 30.30 | 0.00 | — | 0 | 100.75 | PASS |
| 6 | qemu | qmp_quit | orphan_spawn | 30.29 | 0.00 | — | 0 | 100.75 | PASS |
| 7 | qemu | qmp_quit | orphan_spawn | 30.29 | 0.00 | — | 0 | 100.75 | PASS |
| 8 | qemu | qmp_quit | orphan_spawn | 30.25 | 0.00 | — | 0 | 100.67 | PASS |
| 9 | qemu | qmp_quit | orphan_spawn | 30.25 | 0.00 | — | 0 | 100.67 | PASS |
| 10 | qemu | qmp_quit | orphan_spawn | 30.28 | 0.00 | — | 0 | 100.69 | PASS |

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
| orphan_spawn | 10/10 | t_kill_proc_ms | 10 | 30.25 | 30.28 | 30.30 | 30.30 |
| orphan_spawn | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| orphan_spawn | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_verify_ms | 10 | 100.67 | 100.70 | 100.75 | 100.75 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
