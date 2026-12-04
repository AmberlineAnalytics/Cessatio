# Cessatio Scorecard — 2026-12-02T14:20:08.737912+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | stubborn_teardown | 61.11 | 0.00 | — | 0 | 101.63 | PASS |
| 2 | docker | hard | stubborn_teardown | 81.23 | 0.00 | — | 0 | 101.48 | PASS |
| 3 | docker | hard | stubborn_teardown | 71.23 | 0.00 | — | 0 | 101.64 | PASS |
| 4 | docker | hard | stubborn_teardown | 71.07 | 0.00 | — | 0 | 101.40 | PASS |
| 5 | docker | hard | stubborn_teardown | 60.94 | 0.00 | — | 0 | 101.29 | PASS |
| 6 | docker | hard | stubborn_teardown | 71.07 | 0.00 | — | 0 | 101.47 | PASS |
| 7 | docker | hard | stubborn_teardown | 60.88 | 0.00 | — | 0 | 101.40 | PASS |
| 8 | docker | hard | stubborn_teardown | 71.22 | 0.00 | — | 0 | 101.61 | PASS |
| 9 | docker | hard | stubborn_teardown | 71.15 | 0.00 | — | 0 | 101.43 | PASS |
| 10 | docker | hard | stubborn_teardown | 71.05 | 0.00 | — | 0 | 101.34 | PASS |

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
| stubborn_teardown | 10/10 | t_kill_proc_ms | 10 | 60.88 | 71.07 | 81.23 | 81.23 |
| stubborn_teardown | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stubborn_teardown | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_verify_ms | 10 | 101.29 | 101.45 | 101.64 | 101.64 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
