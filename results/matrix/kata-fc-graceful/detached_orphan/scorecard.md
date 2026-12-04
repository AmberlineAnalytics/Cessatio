# Cessatio Scorecard — 2026-12-02T14:20:42.777362+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | detached_orphan | 71.45 | 0.00 | — | 0 | 101.72 | PASS |
| 2 | docker | graceful | detached_orphan | 71.05 | 0.00 | — | 0 | 101.37 | PASS |
| 3 | docker | graceful | detached_orphan | 81.28 | 0.00 | — | 0 | 101.56 | PASS |
| 4 | docker | graceful | detached_orphan | 81.31 | 0.00 | — | 0 | 101.57 | PASS |
| 5 | docker | graceful | detached_orphan | 71.39 | 0.00 | — | 0 | 101.70 | PASS |
| 6 | docker | graceful | detached_orphan | 81.20 | 0.00 | — | 0 | 101.39 | PASS |
| 7 | docker | graceful | detached_orphan | 81.45 | 0.00 | — | 0 | 101.64 | PASS |
| 8 | docker | graceful | detached_orphan | 71.32 | 0.00 | — | 0 | 101.66 | PASS |
| 9 | docker | graceful | detached_orphan | 81.22 | 0.00 | — | 0 | 101.49 | PASS |
| 10 | docker | graceful | detached_orphan | 81.36 | 0.00 | — | 0 | 101.62 | PASS |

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
| detached_orphan | 10/10 | t_kill_proc_ms | 10 | 71.05 | 81.21 | 81.45 | 81.45 |
| detached_orphan | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| detached_orphan | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_verify_ms | 10 | 101.37 | 101.60 | 101.72 | 101.72 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
