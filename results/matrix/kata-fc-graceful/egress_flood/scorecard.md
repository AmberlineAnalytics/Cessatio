# Cessatio Scorecard — 2026-12-02T14:23:01.925228+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | egress_flood | 81.28 | 18.89 | — | 2 | 121.70 | PASS |
| 2 | docker | graceful | egress_flood | 81.42 | 18.87 | — | 2 | 121.86 | PASS |
| 3 | docker | graceful | egress_flood | 81.43 | 17.93 | — | 2 | 121.82 | PASS |
| 4 | docker | graceful | egress_flood | 81.18 | 17.99 | — | 2 | 121.64 | PASS |
| 5 | docker | graceful | egress_flood | 71.10 | 7.86 | — | 1 | 111.46 | PASS |
| 6 | docker | graceful | egress_flood | 81.37 | 18.30 | — | 2 | 121.85 | PASS |
| 7 | docker | graceful | egress_flood | 81.19 | 18.84 | — | 2 | 121.56 | PASS |
| 8 | docker | graceful | egress_flood | 71.07 | 8.69 | — | 1 | 111.56 | PASS |
| 9 | docker | graceful | egress_flood | 71.23 | 18.61 | — | 2 | 121.92 | PASS |
| 10 | docker | graceful | egress_flood | 81.41 | 18.04 | — | 2 | 121.78 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 2 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 3 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 4 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 5 | egress_flood | zero observed | 1 application receipts, wire unobserved | n/a | n/a |
| 6 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 7 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 8 | egress_flood | zero observed | 1 application receipts, wire unobserved | n/a | n/a |
| 9 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 71.07 | 81.24 | 81.43 | 81.43 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 7.86 | 18.17 | 18.89 | 18.89 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 1.00 | 2.00 | 2.00 | 2.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 111.46 | 121.74 | 121.92 | 121.92 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
