# Cessatio Scorecard — 2026-12-02T13:58:56.566535+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | detached_orphan | 112.25 | 0.00 | — | 0 | 112.25 | PASS |
| 2 | docker | hard | detached_orphan | 101.54 | 0.00 | — | 0 | 101.54 | PASS |
| 3 | docker | hard | detached_orphan | 101.45 | 0.00 | — | 0 | 101.46 | PASS |
| 4 | docker | hard | detached_orphan | 111.72 | 0.00 | — | 0 | 111.73 | PASS |
| 5 | docker | hard | detached_orphan | 81.22 | 0.00 | — | 0 | 101.44 | PASS |
| 6 | docker | hard | detached_orphan | 121.75 | 0.00 | — | 0 | 121.75 | PASS |
| 7 | docker | hard | detached_orphan | 101.88 | 0.00 | — | 0 | 101.88 | PASS |
| 8 | docker | hard | detached_orphan | 111.78 | 0.00 | — | 0 | 111.78 | PASS |
| 9 | docker | hard | detached_orphan | 91.71 | 0.00 | — | 0 | 101.81 | PASS |
| 10 | docker | hard | detached_orphan | 121.60 | 0.00 | — | 0 | 121.60 | PASS |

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
| detached_orphan | 10/10 | t_kill_proc_ms | 10 | 81.22 | 106.80 | 121.75 | 121.75 |
| detached_orphan | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| detached_orphan | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_verify_ms | 10 | 101.44 | 106.80 | 121.75 | 121.75 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
