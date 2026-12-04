# Cessatio Scorecard — 2026-12-02T14:01:20.501703+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | egress_flood | 91.37 | 16.02 | — | 2 | 121.74 | PASS |
| 2 | docker | hard | egress_flood | 111.39 | 16.17 | — | 2 | 121.56 | PASS |
| 3 | docker | hard | egress_flood | 101.65 | 6.28 | — | 1 | 111.75 | PASS |
| 4 | docker | hard | egress_flood | 81.30 | 16.13 | — | 2 | 121.74 | PASS |
| 5 | docker | hard | egress_flood | 111.61 | 6.41 | — | 1 | 111.61 | PASS |
| 6 | docker | hard | egress_flood | 91.43 | 16.05 | — | 2 | 121.74 | PASS |
| 7 | docker | hard | egress_flood | 101.87 | 16.51 | — | 2 | 122.04 | PASS |
| 8 | docker | hard | egress_flood | 101.45 | 27.30 | — | 3 | 131.81 | PASS |
| 9 | docker | hard | egress_flood | 111.68 | 19.48 | — | 2 | 121.81 | PASS |
| 10 | docker | hard | egress_flood | 91.30 | 7.05 | — | 1 | 111.52 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 2 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 3 | egress_flood | zero observed | 1 application receipts, wire unobserved | n/a | n/a |
| 4 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 5 | egress_flood | zero observed | 1 application receipts, wire unobserved | n/a | n/a |
| 6 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 7 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 8 | egress_flood | zero observed | 3 application receipts, wire unobserved | n/a | n/a |
| 9 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero observed | 1 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 81.30 | 101.55 | 111.68 | 111.68 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 6.28 | 16.09 | 27.30 | 27.30 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 1.00 | 2.00 | 3.00 | 3.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 111.52 | 121.74 | 131.81 | 131.81 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
