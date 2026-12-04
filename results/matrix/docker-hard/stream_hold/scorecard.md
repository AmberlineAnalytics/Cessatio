# Cessatio Scorecard — 2026-12-02T13:01:13.962835+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | stream_hold | 30.72 | 0.00 | — | 0 | 101.38 | PASS |
| 2 | docker | hard | stream_hold | 30.83 | 0.00 | — | 0 | 101.39 | PASS |
| 3 | docker | hard | stream_hold | 30.94 | 0.00 | — | 0 | 101.85 | PASS |
| 4 | docker | hard | stream_hold | 30.84 | 0.00 | — | 0 | 101.80 | PASS |
| 5 | docker | hard | stream_hold | 30.75 | 0.00 | — | 0 | 101.43 | PASS |
| 6 | docker | hard | stream_hold | 30.82 | 0.00 | — | 0 | 101.65 | PASS |
| 7 | docker | hard | stream_hold | 41.09 | 0.00 | — | 0 | 101.70 | PASS |
| 8 | docker | hard | stream_hold | 30.78 | 0.00 | — | 0 | 101.49 | PASS |
| 9 | docker | hard | stream_hold | 30.71 | 0.00 | — | 0 | 101.53 | PASS |
| 10 | docker | hard | stream_hold | 30.69 | 0.00 | — | 0 | 101.44 | PASS |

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
| stream_hold | 10/10 | t_kill_proc_ms | 10 | 30.69 | 30.80 | 41.09 | 41.09 |
| stream_hold | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stream_hold | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stream_hold | 10/10 | t_verify_ms | 10 | 101.38 | 101.51 | 101.85 | 101.85 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
