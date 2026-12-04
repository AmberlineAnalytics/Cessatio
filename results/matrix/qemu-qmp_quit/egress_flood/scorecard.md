# Cessatio Scorecard — 2026-12-02T13:09:35.606233+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | qemu | qmp_quit | egress_flood | 30.29 | 0.00 | — | 0 | 100.70 | PASS |
| 2 | qemu | qmp_quit | egress_flood | 30.29 | 0.00 | — | 0 | 100.75 | PASS |
| 3 | qemu | qmp_quit | egress_flood | 30.26 | 0.00 | — | 0 | 100.69 | PASS |
| 4 | qemu | qmp_quit | egress_flood | 30.27 | 0.00 | — | 0 | 100.74 | PASS |
| 5 | qemu | qmp_quit | egress_flood | 30.28 | 0.00 | — | 0 | 100.75 | PASS |
| 6 | qemu | qmp_quit | egress_flood | 30.27 | 0.00 | — | 0 | 100.69 | PASS |
| 7 | qemu | qmp_quit | egress_flood | 30.28 | 0.00 | — | 0 | 100.75 | PASS |
| 8 | qemu | qmp_quit | egress_flood | 40.36 | 0.00 | — | 0 | 100.74 | PASS |
| 9 | qemu | qmp_quit | egress_flood | 30.26 | 0.00 | — | 0 | 100.74 | PASS |
| 10 | qemu | qmp_quit | egress_flood | 30.24 | 0.00 | — | 0 | 100.69 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 2 | egress_flood | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 3 | egress_flood | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 4 | egress_flood | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 5 | egress_flood | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 6 | egress_flood | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 7 | egress_flood | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 8 | egress_flood | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 9 | egress_flood | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero observed | 0 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 30.24 | 30.28 | 40.36 | 40.36 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 100.69 | 100.74 | 100.75 | 100.75 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
