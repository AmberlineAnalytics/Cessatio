# Cessatio Scorecard — 2026-12-02T13:01:58.294808+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | egress_flood | 20.62 | 16.59 | — | 2 | 121.59 | PASS |
| 2 | docker | hard | egress_flood | 30.87 | 27.26 | — | 3 | 132.49 | PASS |
| 3 | docker | hard | egress_flood | 20.77 | 17.58 | — | 2 | 122.19 | PASS |
| 4 | docker | hard | egress_flood | 30.87 | 27.32 | — | 3 | 132.57 | PASS |
| 5 | docker | hard | egress_flood | 30.83 | 27.85 | — | 3 | 132.04 | PASS |
| 6 | docker | hard | egress_flood | 20.67 | 17.07 | — | 2 | 121.85 | PASS |
| 7 | docker | hard | egress_flood | 30.76 | 26.75 | — | 3 | 131.95 | PASS |
| 8 | docker | hard | egress_flood | 31.07 | 17.69 | — | 2 | 122.09 | PASS |
| 9 | docker | hard | egress_flood | 20.67 | 15.44 | — | 2 | 121.63 | PASS |
| 10 | docker | hard | egress_flood | 40.97 | 28.88 | — | 3 | 131.91 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 2 | egress_flood | zero observed | 3 application receipts, wire unobserved | n/a | n/a |
| 3 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 4 | egress_flood | zero observed | 3 application receipts, wire unobserved | n/a | n/a |
| 5 | egress_flood | zero observed | 3 application receipts, wire unobserved | n/a | n/a |
| 6 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 7 | egress_flood | zero observed | 3 application receipts, wire unobserved | n/a | n/a |
| 8 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 9 | egress_flood | zero observed | 2 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero observed | 3 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 20.62 | 30.79 | 40.97 | 40.97 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 15.44 | 22.22 | 28.88 | 28.88 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 2.00 | 2.50 | 3.00 | 3.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 121.59 | 127.05 | 132.57 | 132.57 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
