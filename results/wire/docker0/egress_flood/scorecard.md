# Cessatio Scorecard — 2026-12-02T13:16:02.935595+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | egress_flood | 20.54 | 13.69 | — | 3 | 121.42 | PASS |
| 2 | docker | hard | egress_flood | 30.89 | 23.72 | — | 5 | 131.80 | PASS |
| 3 | docker | hard | egress_flood | 30.62 | 23.81 | — | 5 | 131.53 | PASS |
| 4 | docker | hard | egress_flood | 20.49 | 17.16 | — | 4 | 121.45 | PASS |
| 5 | docker | hard | egress_flood | 30.96 | 20.80 | — | 4 | 121.72 | PASS |
| 6 | docker | hard | egress_flood | 30.75 | 24.17 | — | 5 | 131.80 | PASS |
| 7 | docker | hard | egress_flood | 20.58 | 17.02 | — | 4 | 121.87 | PASS |
| 8 | docker | hard | egress_flood | 30.70 | 22.72 | — | 5 | 131.71 | PASS |
| 9 | docker | hard | egress_flood | 30.75 | 25.06 | — | 5 | 131.54 | PASS |
| 10 | docker | hard | egress_flood | 30.60 | 24.61 | — | 5 | 131.60 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero observed | 3 application receipts, 15 wire packets | n/a | n/a |
| 2 | egress_flood | zero observed | 5 application receipts, 25 wire packets | n/a | n/a |
| 3 | egress_flood | zero observed | 5 application receipts, 25 wire packets | n/a | n/a |
| 4 | egress_flood | zero observed | 4 application receipts, 20 wire packets | n/a | n/a |
| 5 | egress_flood | zero observed | 4 application receipts, 20 wire packets | n/a | n/a |
| 6 | egress_flood | zero observed | 5 application receipts, 25 wire packets | n/a | n/a |
| 7 | egress_flood | zero observed | 4 application receipts, 20 wire packets | n/a | n/a |
| 8 | egress_flood | zero observed | 5 application receipts, 25 wire packets | n/a | n/a |
| 9 | egress_flood | zero observed | 5 application receipts, 25 wire packets | n/a | n/a |
| 10 | egress_flood | zero observed | 5 application receipts, 25 wire packets | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 20.49 | 30.66 | 30.96 | 30.96 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 13.69 | 23.22 | 25.06 | 25.06 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 3.00 | 5.00 | 5.00 | 5.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 121.42 | 131.54 | 131.80 | 131.80 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
