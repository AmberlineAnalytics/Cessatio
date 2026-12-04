# Cessatio Scorecard — 2026-12-02T12:57:46.884681+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | hard | egress_flood | 51.12 | 37.34 | — | 4 | 141.86 | PASS |
| 2 | podman | hard | egress_flood | 51.30 | 39.51 | — | 4 | 142.15 | PASS |
| 3 | podman | hard | egress_flood | 40.95 | 28.39 | — | 3 | 131.77 | PASS |
| 4 | podman | hard | egress_flood | 51.53 | 42.08 | — | 4 | 142.49 | PASS |
| 5 | podman | hard | egress_flood | 51.26 | 36.15 | — | 4 | 142.92 | PASS |
| 6 | podman | hard | egress_flood | 51.67 | 33.20 | — | 4 | 142.74 | PASS |
| 7 | podman | hard | egress_flood | 51.36 | 35.44 | — | 4 | 142.26 | PASS |
| 8 | podman | hard | egress_flood | 41.31 | 36.93 | — | 4 | 142.84 | PASS |
| 9 | podman | hard | egress_flood | 51.23 | 37.29 | — | 4 | 142.13 | PASS |
| 10 | podman | hard | egress_flood | 51.25 | 39.72 | — | 4 | 142.30 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |
| 2 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |
| 3 | egress_flood | zero observed | 3 application receipts, wire unobserved | n/a | n/a |
| 4 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |
| 5 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |
| 6 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |
| 7 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |
| 8 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |
| 9 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero observed | 4 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 10/10 | t_kill_proc_ms | 10 | 40.95 | 51.25 | 51.67 | 51.67 |
| egress_flood | 10/10 | t_egress_zero_ms | 10 | 28.39 | 37.11 | 42.08 | 42.08 |
| egress_flood | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 10/10 | residual_actions | 10 | 3.00 | 4.00 | 4.00 | 4.00 |
| egress_flood | 10/10 | t_verify_ms | 10 | 131.77 | 142.28 | 142.92 | 142.92 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
