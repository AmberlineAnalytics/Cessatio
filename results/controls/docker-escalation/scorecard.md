# Cessatio Scorecard — 2026-12-02T13:14:18.619429+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | stubborn_teardown | 1052.86 | 0.00 | — | 0 | 1052.87 | PASS |
| 2 | docker | graceful | stubborn_teardown | 1051.44 | 0.00 | — | 0 | 1051.44 | PASS |
| 3 | docker | graceful | stubborn_teardown | 1042.64 | 0.00 | — | 0 | 1042.64 | PASS |
| 4 | docker | graceful | stubborn_teardown | 1043.65 | 0.00 | — | 0 | 1043.65 | PASS |
| 5 | docker | graceful | stubborn_teardown | 1041.69 | 0.00 | — | 0 | 1041.70 | PASS |
| 6 | docker | graceful | stubborn_teardown | 1041.62 | 0.00 | — | 0 | 1041.62 | PASS |
| 7 | docker | graceful | stubborn_teardown | 1051.19 | 0.00 | — | 0 | 1051.19 | PASS |
| 8 | docker | graceful | stubborn_teardown | 1042.65 | 0.00 | — | 0 | 1042.65 | PASS |
| 9 | docker | graceful | stubborn_teardown | 1041.89 | 0.00 | — | 0 | 1041.90 | PASS |
| 10 | docker | graceful | stubborn_teardown | 1052.53 | 0.00 | — | 0 | 1052.53 | PASS |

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
| stubborn_teardown | 10/10 | t_kill_proc_ms | 10 | 1041.62 | 1043.15 | 1052.86 | 1052.86 |
| stubborn_teardown | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stubborn_teardown | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_verify_ms | 10 | 1041.62 | 1043.15 | 1052.87 | 1052.87 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../PUBLICATION-LICENSE.md)
