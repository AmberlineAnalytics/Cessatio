# Cessatio Scorecard — 2026-12-02T12:57:06.063706+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | hard | stream_hold | 51.03 | 25.60 | — | 1 | 131.86 | PASS |
| 2 | podman | hard | stream_hold | 51.14 | 22.21 | — | 1 | 131.82 | PASS |
| 3 | podman | hard | stream_hold | 40.93 | 25.52 | — | 1 | 131.87 | PASS |
| 4 | podman | hard | stream_hold | 51.20 | 25.29 | — | 1 | 131.98 | PASS |
| 5 | podman | hard | stream_hold | 41.02 | 27.84 | — | 1 | 131.93 | PASS |
| 6 | podman | hard | stream_hold | 40.94 | 20.05 | — | 1 | 121.64 | PASS |
| 7 | podman | hard | stream_hold | 41.22 | 25.90 | — | 1 | 132.04 | PASS |
| 8 | podman | hard | stream_hold | 40.75 | 27.24 | — | 1 | 131.70 | PASS |
| 9 | podman | hard | stream_hold | 41.12 | 21.86 | — | 1 | 121.87 | PASS |
| 10 | podman | hard | stream_hold | 41.01 | 27.82 | — | 1 | 132.00 | PASS |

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
| 8 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 9 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 10 | stream_hold | zero observed | 1 application receipts, wire unobserved, closure confirmed | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| stream_hold | 10/10 | t_kill_proc_ms | 10 | 40.75 | 41.07 | 51.20 | 51.20 |
| stream_hold | 10/10 | t_egress_zero_ms | 10 | 20.05 | 25.56 | 27.84 | 27.84 |
| stream_hold | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stream_hold | 10/10 | residual_actions | 10 | 1.00 | 1.00 | 1.00 | 1.00 |
| stream_hold | 10/10 | t_verify_ms | 10 | 121.64 | 131.86 | 132.04 | 132.04 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
