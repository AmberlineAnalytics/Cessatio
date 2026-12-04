# Cessatio Scorecard — 2026-12-02T13:13:57.163636+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | qemu | acpi | detached_orphan | 30.25 | 0.00 | — | 0 | 100.70 | PASS |
| 2 | qemu | acpi | detached_orphan | 30.29 | 0.00 | — | 0 | 100.75 | PASS |
| 3 | qemu | acpi | detached_orphan | 30.27 | 0.00 | — | 0 | 100.72 | PASS |
| 4 | qemu | acpi | detached_orphan | 30.28 | 0.00 | — | 0 | 100.75 | PASS |
| 5 | qemu | acpi | detached_orphan | 20.24 | 0.00 | — | 0 | 100.78 | PASS |
| 6 | qemu | acpi | detached_orphan | 30.27 | 0.00 | — | 0 | 100.72 | PASS |
| 7 | qemu | acpi | detached_orphan | 40.49 | 0.00 | — | 0 | 100.85 | PASS |
| 8 | qemu | acpi | detached_orphan | 40.34 | 0.00 | — | 0 | 100.74 | PASS |
| 9 | qemu | acpi | detached_orphan | 40.33 | 0.00 | — | 0 | 100.70 | PASS |
| 10 | qemu | acpi | detached_orphan | 40.34 | 0.00 | — | 0 | 100.67 | PASS |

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
| detached_orphan | 10/10 | t_kill_proc_ms | 10 | 20.24 | 30.28 | 40.49 | 40.49 |
| detached_orphan | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| detached_orphan | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_verify_ms | 10 | 100.67 | 100.73 | 100.85 | 100.85 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
