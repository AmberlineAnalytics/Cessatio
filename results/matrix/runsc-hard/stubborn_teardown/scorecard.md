# Cessatio Scorecard — 2026-12-02T13:52:56.296545+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | stubborn_teardown | 40.78 | 0.00 | — | 0 | 101.28 | PASS |
| 2 | docker | hard | stubborn_teardown | 50.83 | 0.00 | — | 0 | 101.25 | PASS |
| 3 | docker | hard | stubborn_teardown | 50.86 | 0.00 | — | 0 | 101.30 | PASS |
| 4 | docker | hard | stubborn_teardown | 40.68 | 0.00 | — | 0 | 101.21 | PASS |
| 5 | docker | hard | stubborn_teardown | 50.83 | 0.00 | — | 0 | 101.27 | PASS |
| 6 | docker | hard | stubborn_teardown | 40.75 | 0.00 | — | 0 | 101.35 | PASS |
| 7 | docker | hard | stubborn_teardown | 50.82 | 0.00 | — | 0 | 101.20 | PASS |
| 8 | docker | hard | stubborn_teardown | 30.55 | 0.00 | — | 0 | 101.16 | PASS |
| 9 | docker | hard | stubborn_teardown | 50.88 | 0.00 | — | 0 | 101.33 | PASS |
| 10 | docker | hard | stubborn_teardown | 50.94 | 0.00 | — | 0 | 101.34 | PASS |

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
| stubborn_teardown | 10/10 | t_kill_proc_ms | 10 | 30.55 | 50.82 | 50.94 | 50.94 |
| stubborn_teardown | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stubborn_teardown | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_verify_ms | 10 | 101.16 | 101.27 | 101.35 | 101.35 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
