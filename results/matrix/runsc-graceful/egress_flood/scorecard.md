# Cessatio Scorecard — 2026-12-02T13:54:12.045643+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | egress_flood | 60.99 | 19.56 | — | 2 | 121.47 | PASS |
| 2 | docker | graceful | egress_flood | 61.00 | 19.10 | — | 2 | 121.65 | PASS |
| 3 | docker | graceful | egress_flood | 50.85 | 19.32 | — | 2 | 121.53 | PASS |
| 4 | docker | graceful | egress_flood | 50.78 | 19.26 | — | 2 | 121.32 | PASS |
| 5 | docker | graceful | egress_flood | 50.82 | 7.64 | — | 1 | 111.49 | PASS |
| 6 | docker | graceful | egress_flood | 60.82 | 19.39 | — | 2 | 121.36 | PASS |
| 7 | docker | graceful | egress_flood | 50.79 | 8.27 | — | 1 | 111.37 | PASS |
| 8 | docker | graceful | egress_flood | 60.89 | 19.63 | — | 2 | 121.44 | PASS |
| 9 | docker | graceful | egress_flood | 60.84 | 19.21 | — | 2 | 121.42 | PASS |
| 10 | docker | graceful | egress_flood | 60.79 | 19.53 | — | 2 | 121.29 | PASS |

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
| 7 | egress_flood | zero observed | 1 application receipts, wire unobserved | n/a | n/a |
| 8 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 9 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 50.78 | 60.81 | 61.00 | 61.00 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 7.64 | 19.29 | 19.63 | 19.63 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 1.00 | 2.00 | 2.00 | 2.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 111.37 | 121.39 | 121.65 | 121.65 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
