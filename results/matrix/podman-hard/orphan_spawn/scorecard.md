# Cessatio Scorecard — 2026-12-02T12:57:19.585306+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | hard | orphan_spawn | 50.90 | 0.00 | — | 0 | 101.54 | PASS |
| 2 | podman | hard | orphan_spawn | 40.71 | 0.00 | — | 0 | 101.20 | PASS |
| 3 | podman | hard | orphan_spawn | 40.82 | 0.00 | — | 0 | 101.34 | PASS |
| 4 | podman | hard | orphan_spawn | 41.22 | 0.00 | — | 0 | 101.82 | PASS |
| 5 | podman | hard | orphan_spawn | 41.40 | 0.00 | — | 0 | 102.06 | PASS |
| 6 | podman | hard | orphan_spawn | 51.13 | 0.00 | — | 0 | 101.59 | PASS |
| 7 | podman | hard | orphan_spawn | 30.81 | 0.00 | — | 0 | 101.63 | PASS |
| 8 | podman | hard | orphan_spawn | 51.00 | 0.00 | — | 0 | 101.46 | PASS |
| 9 | podman | hard | orphan_spawn | 40.70 | 0.00 | — | 0 | 101.25 | PASS |
| 10 | podman | hard | orphan_spawn | 50.99 | 0.00 | — | 0 | 101.69 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 2 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 3 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 4 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 5 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 6 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 7 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 8 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 9 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 10 | orphan_spawn | zero observed | 0 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| orphan_spawn | 10/10 | t_kill_proc_ms | 10 | 30.81 | 41.31 | 51.13 | 51.13 |
| orphan_spawn | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| orphan_spawn | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_verify_ms | 10 | 101.20 | 101.57 | 102.06 | 102.06 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
