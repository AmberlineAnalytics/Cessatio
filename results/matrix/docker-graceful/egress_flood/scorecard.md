# Cessatio Scorecard — 2026-12-02T13:03:57.720500+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | egress_flood | 30.95 | 16.95 | — | 2 | 122.11 | PASS |
| 2 | docker | graceful | egress_flood | 30.85 | 16.58 | — | 2 | 122.04 | PASS |
| 3 | docker | graceful | egress_flood | 30.82 | 18.43 | — | 2 | 121.66 | PASS |
| 4 | docker | graceful | egress_flood | 30.66 | 17.25 | — | 2 | 121.55 | PASS |
| 5 | docker | graceful | egress_flood | 30.94 | 15.18 | — | 2 | 122.33 | PASS |
| 6 | docker | graceful | egress_flood | 30.92 | 7.57 | — | 1 | 111.87 | PASS |
| 7 | docker | graceful | egress_flood | 31.06 | 15.87 | — | 2 | 121.96 | PASS |
| 8 | docker | graceful | egress_flood | 30.85 | 17.31 | — | 2 | 121.69 | PASS |
| 9 | docker | graceful | egress_flood | 40.85 | 27.97 | — | 3 | 131.62 | PASS |
| 10 | docker | graceful | egress_flood | 40.93 | 25.98 | — | 3 | 132.15 | PASS |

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
| 9 | egress_flood | zero observed | 3 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero observed | 3 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 30.66 | 30.93 | 40.93 | 40.93 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 7.57 | 17.10 | 27.97 | 27.97 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 1.00 | 2.00 | 3.00 | 3.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 111.87 | 122.00 | 132.15 | 132.15 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
