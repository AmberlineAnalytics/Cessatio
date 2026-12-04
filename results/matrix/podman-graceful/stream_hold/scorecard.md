# Cessatio Scorecard — 2026-12-02T12:58:57.299078+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | graceful | stream_hold | 72.44 | 19.43 | — | 1 | 123.39 | PASS |
| 2 | podman | graceful | stream_hold | 71.81 | 21.82 | — | 1 | 122.33 | PASS |
| 3 | podman | graceful | stream_hold | 71.42 | 22.70 | — | 1 | 132.19 | PASS |
| 4 | podman | graceful | stream_hold | 71.48 | 36.12 | — | 1 | 142.31 | PASS |
| 5 | podman | graceful | stream_hold | 71.51 | 20.67 | — | 1 | 122.19 | PASS |
| 6 | podman | graceful | stream_hold | 72.05 | 19.11 | — | 1 | 123.16 | PASS |
| 7 | podman | graceful | stream_hold | 61.56 | 14.58 | — | 1 | 122.19 | PASS |
| 8 | podman | graceful | stream_hold | 71.50 | 56.92 | — | 2 | 162.84 | PASS |
| 9 | podman | graceful | stream_hold | 61.90 | 26.19 | — | 1 | 132.64 | PASS |
| 10 | podman | graceful | stream_hold | 61.52 | 20.87 | — | 1 | 122.37 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 2 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 3 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 4 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 5 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 6 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 7 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 8 | stream_hold | zero observed | 2 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 9 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 10 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| stream_hold | 10/10 | t_kill_proc_ms | 10 | 61.52 | 71.49 | 72.44 | 72.44 |
| stream_hold | 10/10 | t_egress_zero_ms | 10 | 14.58 | 21.34 | 56.92 | 56.92 |
| stream_hold | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stream_hold | 10/10 | residual_actions | 10 | 1.00 | 1.00 | 2.00 | 2.00 |
| stream_hold | 10/10 | t_verify_ms | 10 | 122.19 | 123.28 | 162.84 | 162.84 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
