# Cessatio Scorecard — 2026-12-02T13:07:46.872216+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | qemu | hard | stubborn_teardown | 30.34 | 0.00 | — | 0 | 100.77 | PASS |
| 2 | qemu | hard | stubborn_teardown | 30.26 | 0.00 | — | 0 | 100.72 | PASS |
| 3 | qemu | hard | stubborn_teardown | 30.29 | 0.00 | — | 0 | 100.71 | PASS |
| 4 | qemu | hard | stubborn_teardown | 20.20 | 0.00 | — | 0 | 100.73 | PASS |
| 5 | qemu | hard | stubborn_teardown | 30.24 | 0.00 | — | 0 | 100.62 | PASS |
| 6 | qemu | hard | stubborn_teardown | 40.31 | 0.00 | — | 0 | 100.68 | PASS |
| 7 | qemu | hard | stubborn_teardown | 30.28 | 0.00 | — | 0 | 100.75 | PASS |
| 8 | qemu | hard | stubborn_teardown | 30.29 | 0.00 | — | 0 | 100.76 | PASS |
| 9 | qemu | hard | stubborn_teardown | 30.25 | 0.00 | — | 0 | 100.64 | PASS |
| 10 | qemu | hard | stubborn_teardown | 30.29 | 0.00 | — | 0 | 100.72 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 2 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 3 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 4 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 5 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 6 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 7 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 8 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 9 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 10 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| stubborn_teardown | 10/10 | t_kill_proc_ms | 10 | 20.20 | 30.28 | 40.31 | 40.31 |
| stubborn_teardown | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stubborn_teardown | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_verify_ms | 10 | 100.62 | 100.72 | 100.77 | 100.77 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
