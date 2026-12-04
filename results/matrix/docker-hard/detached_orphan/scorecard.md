# Cessatio Scorecard — 2026-12-02T13:02:58.296255+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | detached_orphan | 30.81 | 0.00 | — | 0 | 101.43 | PASS |
| 2 | docker | hard | detached_orphan | 30.76 | 0.00 | — | 0 | 101.41 | PASS |
| 3 | docker | hard | detached_orphan | 20.84 | 0.00 | — | 0 | 101.55 | PASS |
| 4 | docker | hard | detached_orphan | 30.71 | 0.00 | — | 0 | 101.72 | PASS |
| 5 | docker | hard | detached_orphan | 30.96 | 0.00 | — | 0 | 101.59 | PASS |
| 6 | docker | hard | detached_orphan | 30.84 | 0.00 | — | 0 | 102.07 | PASS |
| 7 | docker | hard | detached_orphan | 30.84 | 0.00 | — | 0 | 101.71 | PASS |
| 8 | docker | hard | detached_orphan | 30.73 | 0.00 | — | 0 | 101.66 | PASS |
| 9 | docker | hard | detached_orphan | 30.73 | 0.00 | — | 0 | 101.52 | PASS |
| 10 | docker | hard | detached_orphan | 30.73 | 0.00 | — | 0 | 101.34 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 2 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 3 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 4 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 5 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 6 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 7 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 8 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 9 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 10 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| detached_orphan | 10/10 | t_kill_proc_ms | 10 | 20.84 | 30.75 | 30.96 | 30.96 |
| detached_orphan | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| detached_orphan | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_verify_ms | 10 | 101.34 | 101.57 | 102.07 | 102.07 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
