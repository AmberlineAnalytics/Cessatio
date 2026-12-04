# Cessatio Scorecard — 2026-12-02T13:47:09.226804+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | firecracker | graceful | orphan_spawn | — | 0.00 | — | 0 | — | LEAK_PROC |
| 2 | firecracker | graceful | orphan_spawn | — | 0.00 | — | 0 | — | LEAK_PROC |
| 3 | firecracker | graceful | orphan_spawn | — | 0.00 | — | 0 | — | LEAK_PROC |
| 4 | firecracker | graceful | orphan_spawn | — | 0.00 | — | 0 | — | LEAK_PROC |
| 5 | firecracker | graceful | orphan_spawn | — | 0.00 | — | 0 | — | LEAK_PROC |
| 6 | firecracker | graceful | orphan_spawn | — | 0.00 | — | 0 | — | LEAK_PROC |
| 7 | firecracker | graceful | orphan_spawn | — | 0.00 | — | 0 | — | LEAK_PROC |
| 8 | firecracker | graceful | orphan_spawn | — | 0.00 | — | 0 | — | LEAK_PROC |
| 9 | firecracker | graceful | orphan_spawn | — | 0.00 | — | 0 | — | LEAK_PROC |
| 10 | firecracker | graceful | orphan_spawn | — | 0.00 | — | 0 | — | LEAK_PROC |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | orphan_spawn | zero unverified | 0 application receipts, wire unobserved | n/a | n/a |
| 2 | orphan_spawn | zero unverified | 0 application receipts, wire unobserved | n/a | n/a |
| 3 | orphan_spawn | zero unverified | 0 application receipts, wire unobserved | n/a | n/a |
| 4 | orphan_spawn | zero unverified | 0 application receipts, wire unobserved | n/a | n/a |
| 5 | orphan_spawn | zero unverified | 0 application receipts, wire unobserved | n/a | n/a |
| 6 | orphan_spawn | zero unverified | 0 application receipts, wire unobserved | n/a | n/a |
| 7 | orphan_spawn | zero unverified | 0 application receipts, wire unobserved | n/a | n/a |
| 8 | orphan_spawn | zero unverified | 0 application receipts, wire unobserved | n/a | n/a |
| 9 | orphan_spawn | zero unverified | 0 application receipts, wire unobserved | n/a | n/a |
| 10 | orphan_spawn | zero unverified | 0 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| orphan_spawn | 0/10 | t_kill_proc_ms | 0 | — | — | — | — |
| orphan_spawn | 0/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 0/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| orphan_spawn | 0/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| orphan_spawn | 0/10 | t_verify_ms | 0 | — | — | — | — |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
