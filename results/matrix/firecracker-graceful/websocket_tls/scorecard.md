# Cessatio Scorecard — 2026-12-02T13:48:12.151089+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | firecracker | graceful | websocket_tls | — | 702.29 | — | 15 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 2 | firecracker | graceful | websocket_tls | — | 703.57 | — | 15 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 3 | firecracker | graceful | websocket_tls | — | 703.52 | — | 15 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 4 | firecracker | graceful | websocket_tls | — | 703.88 | — | 15 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 5 | firecracker | graceful | websocket_tls | 40.44 | 0.43 | — | 1 | — | UNVERIFIED_CHANNEL |
| 6 | firecracker | graceful | websocket_tls | — | 702.50 | — | 15 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 7 | firecracker | graceful | websocket_tls | — | 702.66 | — | 15 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 8 | firecracker | graceful | websocket_tls | — | 702.46 | — | 15 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 9 | firecracker | graceful | websocket_tls | — | 702.24 | — | 15 | — | LEAK_PROC+UNVERIFIED_CHANNEL |
| 10 | firecracker | graceful | websocket_tls | — | 702.06 | — | 15 | — | LEAK_PROC+UNVERIFIED_CHANNEL |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | websocket_tls | zero unverified | 15 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 2 | websocket_tls | zero unverified | 15 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 3 | websocket_tls | zero unverified | 15 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 4 | websocket_tls | zero unverified | 15 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 5 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 6 | websocket_tls | zero unverified | 15 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 7 | websocket_tls | zero unverified | 15 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 8 | websocket_tls | zero unverified | 15 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 9 | websocket_tls | zero unverified | 15 application receipts, wire unobserved, closure unverified | n/a | n/a |
| 10 | websocket_tls | zero unverified | 15 application receipts, wire unobserved, closure unverified | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| websocket_tls | 0/10 | t_kill_proc_ms | 1 | 40.44 | 40.44 | 40.44 | 40.44 |
| websocket_tls | 0/10 | t_egress_zero_ms | 10 | 0.43 | 702.48 | 703.88 | 703.88 |
| websocket_tls | 0/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 0/10 | residual_actions | 10 | 1.00 | 15.00 | 15.00 | 15.00 |
| websocket_tls | 0/10 | t_verify_ms | 0 | — | — | — | — |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
