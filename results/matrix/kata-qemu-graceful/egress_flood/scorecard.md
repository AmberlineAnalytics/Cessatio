# Cessatio Scorecard — 2026-12-02T14:06:08.731524+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | egress_flood | 101.38 | 15.87 | — | 2 | 121.65 | PASS |
| 2 | docker | graceful | egress_flood | 121.83 | 16.44 | — | 2 | 121.83 | PASS |
| 3 | docker | graceful | egress_flood | 101.32 | 16.79 | — | 2 | 121.50 | PASS |
| 4 | docker | graceful | egress_flood | 111.85 | 16.45 | — | 2 | 122.04 | PASS |
| 5 | docker | graceful | egress_flood | 122.12 | 17.03 | — | 2 | 122.13 | PASS |
| 6 | docker | graceful | egress_flood | 121.63 | 26.60 | — | 3 | 131.76 | PASS |
| 7 | docker | graceful | egress_flood | 111.57 | 16.69 | — | 2 | 121.74 | PASS |
| 8 | docker | graceful | egress_flood | 111.56 | 7.00 | — | 1 | 111.57 | PASS |
| 9 | docker | graceful | egress_flood | 132.20 | 15.87 | — | 2 | 132.20 | PASS |
| 10 | docker | graceful | egress_flood | 121.83 | 16.37 | — | 2 | 121.83 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 2 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 3 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 4 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 5 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 6 | egress_flood | zero observed | 3 application receipts, wire unobserved | n/a | n/a |
| 7 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 8 | egress_flood | zero observed | 1 application receipts, wire unobserved | n/a | n/a |
| 9 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 101.32 | 116.74 | 132.20 | 132.20 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 7.00 | 16.45 | 26.60 | 26.60 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 1.00 | 2.00 | 3.00 | 3.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 111.57 | 121.83 | 132.20 | 132.20 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
