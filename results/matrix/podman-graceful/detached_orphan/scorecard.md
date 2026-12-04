# Cessatio Scorecard — 2026-12-02T13:01:00.011280+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | graceful | detached_orphan | 61.77 | 0.00 | — | 0 | 102.33 | PASS |
| 2 | podman | graceful | detached_orphan | 71.97 | 0.00 | — | 0 | 102.68 | PASS |
| 3 | podman | graceful | detached_orphan | 71.51 | 0.00 | — | 0 | 101.86 | PASS |
| 4 | podman | graceful | detached_orphan | 62.21 | 0.00 | — | 0 | 102.83 | PASS |
| 5 | podman | graceful | detached_orphan | 71.42 | 0.00 | — | 0 | 101.76 | PASS |
| 6 | podman | graceful | detached_orphan | 62.40 | 0.00 | — | 0 | 103.02 | PASS |
| 7 | podman | graceful | detached_orphan | 71.92 | 0.00 | — | 0 | 102.44 | PASS |
| 8 | podman | graceful | detached_orphan | 71.48 | 0.00 | — | 0 | 101.80 | PASS |
| 9 | podman | graceful | detached_orphan | 61.85 | 0.00 | — | 0 | 102.39 | PASS |
| 10 | podman | graceful | detached_orphan | 61.46 | 0.00 | — | 0 | 102.05 | PASS |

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
| detached_orphan | 10/10 | t_kill_proc_ms | 10 | 61.46 | 66.91 | 71.97 | 71.97 |
| detached_orphan | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| detached_orphan | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| detached_orphan | 10/10 | t_verify_ms | 10 | 101.76 | 102.36 | 103.02 | 103.02 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
