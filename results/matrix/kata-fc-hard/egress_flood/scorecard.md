# Cessatio Scorecard — 2026-12-02T14:18:24.829750+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | egress_flood | 61.41 | 19.07 | — | 2 | 122.02 | PASS |
| 2 | docker | hard | egress_flood | 81.50 | 19.41 | — | 2 | 121.86 | PASS |
| 3 | docker | hard | egress_flood | 81.25 | 18.46 | — | 2 | 121.80 | PASS |
| 4 | docker | hard | egress_flood | 71.28 | 8.08 | — | 1 | 111.73 | PASS |
| 5 | docker | hard | egress_flood | 71.59 | 18.57 | — | 2 | 122.25 | PASS |
| 6 | docker | hard | egress_flood | 71.33 | 18.40 | — | 2 | 121.92 | PASS |
| 7 | docker | hard | egress_flood | 61.17 | 20.91 | — | 2 | 122.48 | PASS |
| 8 | docker | hard | egress_flood | 71.28 | 18.23 | — | 2 | 121.80 | PASS |
| 9 | docker | hard | egress_flood | 71.24 | 18.16 | — | 2 | 121.78 | PASS |
| 10 | docker | hard | egress_flood | 71.14 | 17.94 | — | 2 | 121.68 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 2 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 3 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 4 | egress_flood | zero observed | 1 application receipts, wire unobserved | n/a | n/a |
| 5 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 6 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 7 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 8 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 9 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 61.17 | 71.28 | 81.50 | 81.50 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 8.08 | 18.43 | 20.91 | 20.91 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 1.00 | 2.00 | 2.00 | 2.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 111.73 | 121.83 | 122.48 | 122.48 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
