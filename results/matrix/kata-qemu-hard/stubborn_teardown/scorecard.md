# Cessatio Scorecard — 2026-12-02T14:03:09.385385+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | stubborn_teardown | 111.58 | 0.00 | — | 0 | 111.58 | PASS |
| 2 | docker | hard | stubborn_teardown | 111.59 | 0.00 | — | 0 | 111.59 | PASS |
| 3 | docker | hard | stubborn_teardown | 101.53 | 0.00 | — | 0 | 101.53 | PASS |
| 4 | docker | hard | stubborn_teardown | 122.16 | 0.00 | — | 0 | 122.16 | PASS |
| 5 | docker | hard | stubborn_teardown | 121.81 | 0.00 | — | 0 | 121.81 | PASS |
| 6 | docker | hard | stubborn_teardown | 131.95 | 0.00 | — | 0 | 131.95 | PASS |
| 7 | docker | hard | stubborn_teardown | 101.66 | 0.00 | — | 0 | 101.67 | PASS |
| 8 | docker | hard | stubborn_teardown | 111.82 | 0.00 | — | 0 | 111.83 | PASS |
| 9 | docker | hard | stubborn_teardown | 91.41 | 0.00 | — | 0 | 101.55 | PASS |
| 10 | docker | hard | stubborn_teardown | 111.61 | 0.00 | — | 0 | 111.61 | PASS |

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
| stubborn_teardown | 10/10 | t_kill_proc_ms | 10 | 91.41 | 111.60 | 131.95 | 131.95 |
| stubborn_teardown | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stubborn_teardown | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_verify_ms | 10 | 101.53 | 111.60 | 131.95 | 131.95 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
