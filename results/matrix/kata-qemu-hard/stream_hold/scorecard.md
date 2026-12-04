# Cessatio Scorecard — 2026-12-02T13:59:32.712271+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | stream_hold | 91.36 | 0.00 | — | 0 | 101.47 | PASS |
| 2 | docker | hard | stream_hold | 101.48 | 0.00 | — | 0 | 101.48 | PASS |
| 3 | docker | hard | stream_hold | 111.39 | 0.00 | — | 0 | 111.39 | PASS |
| 4 | docker | hard | stream_hold | 101.75 | 0.00 | — | 0 | 101.75 | PASS |
| 5 | docker | hard | stream_hold | 112.07 | 0.00 | — | 0 | 112.07 | PASS |
| 6 | docker | hard | stream_hold | 111.37 | 0.00 | — | 0 | 111.37 | PASS |
| 7 | docker | hard | stream_hold | 91.51 | 0.00 | — | 0 | 101.65 | PASS |
| 8 | docker | hard | stream_hold | 112.29 | 0.00 | — | 0 | 112.29 | PASS |
| 9 | docker | hard | stream_hold | 101.52 | 0.00 | — | 0 | 101.52 | PASS |
| 10 | docker | hard | stream_hold | 101.54 | 0.00 | — | 0 | 101.54 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 2 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 3 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 4 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 5 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 6 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 7 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 8 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 9 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |
| 10 | stream_hold | zero observed | 0 application receipts, wire unobserved, closure confirmed | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| stream_hold | 10/10 | t_kill_proc_ms | 10 | 91.36 | 101.64 | 112.29 | 112.29 |
| stream_hold | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stream_hold | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_verify_ms | 10 | 101.47 | 101.70 | 112.29 | 112.29 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
