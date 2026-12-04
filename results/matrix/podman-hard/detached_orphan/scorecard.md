# Cessatio Scorecard — 2026-12-02T12:58:43.211756+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | hard | detached_orphan | 51.15 | 0.00 | — | 0 | 101.79 | PASS |
| 2 | podman | hard | detached_orphan | 51.46 | 0.00 | — | 0 | 102.03 | PASS |
| 3 | podman | hard | detached_orphan | 51.41 | 0.00 | — | 0 | 101.97 | PASS |
| 4 | podman | hard | detached_orphan | 51.27 | 0.00 | — | 0 | 101.95 | PASS |
| 5 | podman | hard | detached_orphan | 51.57 | 0.00 | — | 0 | 102.27 | PASS |
| 6 | podman | hard | detached_orphan | 51.37 | 0.00 | — | 0 | 101.95 | PASS |
| 7 | podman | hard | detached_orphan | 52.10 | 0.00 | — | 0 | 103.37 | PASS |
| 8 | podman | hard | detached_orphan | 52.00 | 0.00 | — | 0 | 102.81 | PASS |
| 9 | podman | hard | detached_orphan | 51.51 | 0.00 | — | 0 | 102.13 | PASS |
| 10 | podman | hard | detached_orphan | 51.70 | 0.00 | — | 0 | 102.31 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 2 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 3 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 4 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 5 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 6 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 7 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 8 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 9 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 10 | detached_orphan | zero observed | 0 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| detached_orphan | 10/10 | t_kill_proc_ms | 10 | 51.15 | 51.49 | 52.10 | 52.10 |
| detached_orphan | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| detached_orphan | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_verify_ms | 10 | 101.79 | 102.08 | 103.37 | 103.37 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
