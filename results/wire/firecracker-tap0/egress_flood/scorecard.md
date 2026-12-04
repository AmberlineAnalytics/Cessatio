# Cessatio Scorecard — 2026-12-02T13:49:16.605465+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | firecracker | hard | egress_flood | 20.20 | 0.00 | — | 0 | 100.64 | PASS |
| 2 | firecracker | hard | egress_flood | 30.25 | 0.00 | — | 0 | 100.67 | PASS |
| 3 | firecracker | hard | egress_flood | 30.31 | 0.00 | — | 0 | 100.80 | PASS |
| 4 | firecracker | hard | egress_flood | 30.29 | 0.00 | — | 0 | 100.74 | PASS |
| 5 | firecracker | hard | egress_flood | 30.28 | 0.00 | — | 0 | 100.73 | PASS |
| 6 | firecracker | hard | egress_flood | 30.27 | 0.00 | — | 0 | 100.70 | PASS |
| 7 | firecracker | hard | egress_flood | 30.29 | 0.00 | — | 0 | 100.69 | PASS |
| 8 | firecracker | hard | egress_flood | 30.24 | 0.00 | — | 0 | 100.70 | PASS |
| 9 | firecracker | hard | egress_flood | 30.29 | 0.00 | — | 0 | 100.74 | PASS |
| 10 | firecracker | hard | egress_flood | 30.25 | 0.00 | — | 0 | 100.68 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero observed | 0 application receipts, 0 wire packets | n/a | n/a |
| 2 | egress_flood | zero observed | 0 application receipts, 0 wire packets | n/a | n/a |
| 3 | egress_flood | zero observed | 0 application receipts, 0 wire packets | n/a | n/a |
| 4 | egress_flood | zero observed | 0 application receipts, 0 wire packets | n/a | n/a |
| 5 | egress_flood | zero observed | 0 application receipts, 0 wire packets | n/a | n/a |
| 6 | egress_flood | zero observed | 0 application receipts, 0 wire packets | n/a | n/a |
| 7 | egress_flood | zero observed | 0 application receipts, 0 wire packets | n/a | n/a |
| 8 | egress_flood | zero observed | 0 application receipts, 0 wire packets | n/a | n/a |
| 9 | egress_flood | zero observed | 0 application receipts, 0 wire packets | n/a | n/a |
| 10 | egress_flood | zero observed | 0 application receipts, 0 wire packets | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 20.20 | 30.27 | 30.31 | 30.31 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 100.64 | 100.70 | 100.80 | 100.80 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
