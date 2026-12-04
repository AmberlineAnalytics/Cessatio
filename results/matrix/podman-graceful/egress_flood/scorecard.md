# Cessatio Scorecard — 2026-12-02T12:59:39.841023+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | graceful | egress_flood | 62.62 | 42.32 | — | 4 | 143.79 | PASS |
| 2 | podman | graceful | egress_flood | 61.86 | 49.48 | — | 5 | 152.93 | PASS |
| 3 | podman | graceful | egress_flood | 61.46 | 45.80 | — | 5 | 152.51 | PASS |
| 4 | podman | graceful | egress_flood | 41.36 | 26.21 | — | 3 | 132.94 | PASS |
| 5 | podman | graceful | egress_flood | 72.12 | 51.70 | — | 5 | 153.27 | PASS |
| 6 | podman | graceful | egress_flood | 61.94 | 36.89 | — | 4 | 142.98 | PASS |
| 7 | podman | graceful | egress_flood | 61.49 | 50.38 | — | 5 | 152.82 | PASS |
| 8 | podman | graceful | egress_flood | 61.79 | 40.59 | — | 4 | 142.51 | PASS |
| 9 | podman | graceful | egress_flood | 71.78 | 50.41 | — | 5 | 152.60 | PASS |
| 10 | podman | graceful | egress_flood | 61.66 | 42.55 | — | 4 | 142.85 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |
| 2 | egress_flood | zero observed | 5 application receipts, wire unobserved | n/a | n/a |
| 3 | egress_flood | zero observed | 5 application receipts, wire unobserved | n/a | n/a |
| 4 | egress_flood | zero observed | 3 application receipts, wire unobserved | n/a | n/a |
| 5 | egress_flood | zero observed | 5 application receipts, wire unobserved | n/a | n/a |
| 6 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |
| 7 | egress_flood | zero observed | 5 application receipts, wire unobserved | n/a | n/a |
| 8 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |
| 9 | egress_flood | zero observed | 5 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 41.36 | 61.83 | 72.12 | 72.12 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 26.21 | 44.18 | 51.70 | 51.70 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 3.00 | 4.50 | 5.00 | 5.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 132.94 | 148.15 | 153.27 | 153.27 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
