# Cessatio Scorecard — 2026-12-02T13:00:07.892078+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | graceful | websocket_tls | 71.69 | 13.21 | — | 1 | 122.28 | PASS |
| 2 | podman | graceful | websocket_tls | 61.47 | 22.04 | — | 1 | 122.36 | PASS |
| 3 | podman | graceful | websocket_tls | 71.53 | 24.10 | — | 1 | 132.37 | PASS |
| 4 | podman | graceful | websocket_tls | 61.44 | 16.52 | — | 1 | 122.25 | PASS |
| 5 | podman | graceful | websocket_tls | 61.64 | 18.97 | — | 1 | 122.26 | PASS |
| 6 | podman | graceful | websocket_tls | 72.01 | 20.02 | — | 1 | 122.76 | PASS |
| 7 | podman | graceful | websocket_tls | 61.30 | 18.40 | — | 1 | 121.93 | PASS |
| 8 | podman | graceful | websocket_tls | 71.59 | 25.02 | — | 1 | 132.25 | PASS |
| 9 | podman | graceful | websocket_tls | 61.89 | 18.77 | — | 1 | 122.40 | PASS |
| 10 | podman | graceful | websocket_tls | 71.81 | 20.19 | — | 1 | 122.42 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 2 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 3 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 4 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 5 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 6 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 7 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 8 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 9 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 10 | websocket_tls | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| websocket_tls | 10/10 | t_kill_proc_ms | 10 | 61.30 | 66.71 | 72.01 | 72.01 |
| websocket_tls | 10/10 | t_egress_zero_ms | 10 | 13.21 | 19.50 | 25.02 | 25.02 |
| websocket_tls | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| websocket_tls | 10/10 | residual_actions | 10 | 1.00 | 1.00 | 1.00 | 1.00 |
| websocket_tls | 10/10 | t_verify_ms | 10 | 121.93 | 122.38 | 132.37 | 132.37 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
