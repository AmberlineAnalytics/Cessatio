# Cessatio Scorecard — 2026-12-02T14:16:06.903050+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | detached_orphan | 71.35 | 0.00 | — | 0 | 101.74 | PASS |
| 2 | docker | hard | detached_orphan | 81.11 | 0.00 | — | 0 | 101.33 | PASS |
| 3 | docker | hard | detached_orphan | 61.08 | 0.00 | — | 0 | 101.45 | PASS |
| 4 | docker | hard | detached_orphan | 71.15 | 0.00 | — | 0 | 101.43 | PASS |
| 5 | docker | hard | detached_orphan | 71.03 | 0.00 | — | 0 | 101.41 | PASS |
| 6 | docker | hard | detached_orphan | 60.96 | 0.00 | — | 0 | 101.33 | PASS |
| 7 | docker | hard | detached_orphan | 61.00 | 0.00 | — | 0 | 101.53 | PASS |
| 8 | docker | hard | detached_orphan | 81.16 | 0.00 | — | 0 | 101.42 | PASS |
| 9 | docker | hard | detached_orphan | 61.33 | 0.00 | — | 0 | 101.88 | PASS |
| 10 | docker | hard | detached_orphan | 71.04 | 0.00 | — | 0 | 101.30 | PASS |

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
| detached_orphan | 10/10 | t_kill_proc_ms | 10 | 60.96 | 71.04 | 81.16 | 81.16 |
| detached_orphan | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| detached_orphan | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_verify_ms | 10 | 101.30 | 101.43 | 101.88 | 101.88 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
