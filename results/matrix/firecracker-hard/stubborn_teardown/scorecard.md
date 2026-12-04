# Cessatio Scorecard — 2026-12-02T13:46:22.859112+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | firecracker | hard | stubborn_teardown | 20.22 | 0.00 | — | 0 | 100.72 | PASS |
| 2 | firecracker | hard | stubborn_teardown | 30.26 | 0.00 | — | 0 | 100.70 | PASS |
| 3 | firecracker | hard | stubborn_teardown | 30.29 | 0.00 | — | 0 | 100.72 | PASS |
| 4 | firecracker | hard | stubborn_teardown | 30.27 | 0.00 | — | 0 | 100.74 | PASS |
| 5 | firecracker | hard | stubborn_teardown | 30.29 | 0.00 | — | 0 | 100.71 | PASS |
| 6 | firecracker | hard | stubborn_teardown | 30.23 | 0.00 | — | 0 | 100.62 | PASS |
| 7 | firecracker | hard | stubborn_teardown | 30.31 | 0.00 | — | 0 | 100.80 | PASS |
| 8 | firecracker | hard | stubborn_teardown | 30.28 | 0.00 | — | 0 | 100.71 | PASS |
| 9 | firecracker | hard | stubborn_teardown | 20.21 | 0.00 | — | 0 | 100.67 | PASS |
| 10 | firecracker | hard | stubborn_teardown | 30.27 | 0.00 | — | 0 | 100.72 | PASS |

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
| stubborn_teardown | 10/10 | t_kill_proc_ms | 10 | 20.21 | 30.27 | 30.31 | 30.31 |
| stubborn_teardown | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stubborn_teardown | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_verify_ms | 10 | 100.62 | 100.72 | 100.80 | 100.80 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
