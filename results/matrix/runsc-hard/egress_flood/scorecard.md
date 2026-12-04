# Cessatio Scorecard — 2026-12-02T13:52:10.421309+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | egress_flood | 50.97 | 19.01 | — | 2 | 121.47 | PASS |
| 2 | docker | hard | egress_flood | 40.70 | 17.23 | — | 2 | 121.47 | PASS |
| 3 | docker | hard | egress_flood | 50.78 | 19.38 | — | 2 | 121.56 | PASS |
| 4 | docker | hard | egress_flood | 50.86 | 18.98 | — | 2 | 121.40 | PASS |
| 5 | docker | hard | egress_flood | 50.74 | 19.58 | — | 2 | 121.26 | PASS |
| 6 | docker | hard | egress_flood | 40.99 | 7.65 | — | 1 | 111.62 | PASS |
| 7 | docker | hard | egress_flood | 50.84 | 19.85 | — | 2 | 121.51 | PASS |
| 8 | docker | hard | egress_flood | 50.85 | 19.23 | — | 2 | 121.37 | PASS |
| 9 | docker | hard | egress_flood | 50.66 | 19.64 | — | 2 | 121.23 | PASS |
| 10 | docker | hard | egress_flood | 40.81 | 18.53 | — | 2 | 121.56 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 2 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 3 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 4 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 5 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 6 | egress_flood | zero observed | 1 application receipts, wire unobserved | n/a | n/a |
| 7 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 8 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 9 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 40.70 | 50.76 | 50.97 | 50.97 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 7.65 | 19.12 | 19.85 | 19.85 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 1.00 | 2.00 | 2.00 | 2.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 111.62 | 121.44 | 121.56 | 121.56 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
