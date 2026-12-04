# Cessatio Scorecard — 2026-12-02T12:59:11.360133+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | graceful | orphan_spawn | 71.57 | 0.00 | — | 0 | 102.00 | PASS |
| 2 | podman | graceful | orphan_spawn | 61.37 | 0.00 | — | 0 | 101.82 | PASS |
| 3 | podman | graceful | orphan_spawn | 71.65 | 0.00 | — | 0 | 101.94 | PASS |
| 4 | podman | graceful | orphan_spawn | 71.72 | 0.00 | — | 0 | 102.26 | PASS |
| 5 | podman | graceful | orphan_spawn | 72.44 | 0.00 | — | 0 | 103.24 | PASS |
| 6 | podman | graceful | orphan_spawn | 51.52 | 0.00 | — | 0 | 102.42 | PASS |
| 7 | podman | graceful | orphan_spawn | 71.89 | 0.00 | — | 0 | 102.48 | PASS |
| 8 | podman | graceful | orphan_spawn | 61.46 | 0.00 | — | 0 | 102.14 | PASS |
| 9 | podman | graceful | orphan_spawn | 61.59 | 0.00 | — | 0 | 102.08 | PASS |
| 10 | podman | graceful | orphan_spawn | 52.19 | 0.00 | — | 0 | 102.92 | PASS |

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
| orphan_spawn | 10/10 | t_kill_proc_ms | 10 | 51.52 | 66.58 | 72.44 | 72.44 |
| orphan_spawn | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| orphan_spawn | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 10/10 | t_verify_ms | 10 | 101.82 | 102.20 | 103.24 | 103.24 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
