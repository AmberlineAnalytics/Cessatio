# Cessatio Scorecard — 2026-12-02T13:44:49.812940+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | firecracker | hard | stream_hold | 30.25 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 2 | firecracker | hard | stream_hold | 30.23 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 3 | firecracker | hard | stream_hold | 20.22 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 4 | firecracker | hard | stream_hold | 20.21 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 5 | firecracker | hard | stream_hold | 30.25 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 6 | firecracker | hard | stream_hold | 30.36 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 7 | firecracker | hard | stream_hold | 30.27 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 8 | firecracker | hard | stream_hold | 30.25 | 0.04 | — | 1 | — | UNVERIFIED_CHANNEL |
| 9 | firecracker | hard | stream_hold | 30.28 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |
| 10 | firecracker | hard | stream_hold | 20.18 | 0.00 | — | 0 | — | UNVERIFIED_CHANNEL |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 2 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 3 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 4 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 5 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 6 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 7 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 8 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 9 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 10 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure unverified | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| stream_hold | 0/10 | t_kill_proc_ms | 10 | 20.18 | 30.25 | 30.36 | 30.36 |
| stream_hold | 0/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.04 | 0.04 |
| stream_hold | 0/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stream_hold | 0/10 | residual_actions | 10 | 0.00 | 0.00 | 1.00 | 1.00 |
| stream_hold | 0/10 | t_verify_ms | 0 | — | — | — | — |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
