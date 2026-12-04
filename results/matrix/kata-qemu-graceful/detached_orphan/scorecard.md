# Cessatio Scorecard — 2026-12-02T14:03:44.614999+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | detached_orphan | 111.69 | 0.00 | — | 0 | 111.69 | PASS |
| 2 | docker | graceful | detached_orphan | 112.08 | 0.00 | — | 0 | 112.08 | PASS |
| 3 | docker | graceful | detached_orphan | 102.12 | 0.00 | — | 0 | 102.13 | PASS |
| 4 | docker | graceful | detached_orphan | 111.99 | 0.00 | — | 0 | 111.99 | PASS |
| 5 | docker | graceful | detached_orphan | 101.78 | 0.00 | — | 0 | 101.78 | PASS |
| 6 | docker | graceful | detached_orphan | 131.72 | 0.00 | — | 0 | 131.72 | PASS |
| 7 | docker | graceful | detached_orphan | 122.00 | 0.00 | — | 0 | 122.00 | PASS |
| 8 | docker | graceful | detached_orphan | 121.55 | 0.00 | — | 0 | 121.55 | PASS |
| 9 | docker | graceful | detached_orphan | 121.95 | 0.00 | — | 0 | 121.96 | PASS |
| 10 | docker | graceful | detached_orphan | 111.86 | 0.00 | — | 0 | 111.86 | PASS |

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
| detached_orphan | 10/10 | t_kill_proc_ms | 10 | 101.78 | 112.03 | 131.72 | 131.72 |
| detached_orphan | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| detached_orphan | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_verify_ms | 10 | 101.78 | 112.04 | 131.72 | 131.72 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
