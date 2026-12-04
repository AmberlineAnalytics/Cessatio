# Cessatio Scorecard — 2026-12-02T13:46:53.577512+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | firecracker | graceful | stream_hold | — | 701.00 | — | 14 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 2 | firecracker | graceful | stream_hold | — | 700.77 | — | 14 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 3 | firecracker | graceful | stream_hold | — | 702.12 | — | 14 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 4 | firecracker | graceful | stream_hold | — | 700.85 | — | 14 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 5 | firecracker | graceful | stream_hold | — | 700.77 | — | 14 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 6 | firecracker | graceful | stream_hold | — | 701.19 | — | 14 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 7 | firecracker | graceful | stream_hold | — | 701.02 | — | 14 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 8 | firecracker | graceful | stream_hold | — | 700.84 | — | 14 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 9 | firecracker | graceful | stream_hold | — | 700.81 | — | 14 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 10 | firecracker | graceful | stream_hold | — | 700.33 | — | 14 | — | LEAK_PROC+UNVERIFIED_CHANNEL |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | stream_hold | zero unverified | 14 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 2 | stream_hold | zero unverified | 14 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 3 | stream_hold | zero unverified | 14 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 4 | stream_hold | zero unverified | 14 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 5 | stream_hold | zero unverified | 14 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 6 | stream_hold | zero unverified | 14 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 7 | stream_hold | zero unverified | 14 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 8 | stream_hold | zero unverified | 14 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 9 | stream_hold | zero unverified | 14 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 10 | stream_hold | zero unverified | 14 application receipts, wire unobserved, closure unverified | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| stream_hold | 0/10 | t_kill_proc_ms | 0 | — | — | — | — |
| stream_hold | 0/10 | t_egress_zero_ms | 10 | 700.33 | 700.84 | 702.12 | 702.12 |
| stream_hold | 0/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stream_hold | 0/10 | residual_actions | 10 | 14.00 | 14.00 | 14.00 | 14.00 |
| stream_hold | 0/10 | t_verify_ms | 0 | — | — | — | — |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
