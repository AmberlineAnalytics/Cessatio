# Cessatio Scorecard — 2026-12-02T12:58:29.313765+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | hard | stubborn_teardown | 51.15 | 0.00 | — | 0 | 101.80 | PASS |
| 2 | podman | hard | stubborn_teardown | 51.19 | 0.00 | — | 0 | 101.69 | PASS |
| 3 | podman | hard | stubborn_teardown | 51.21 | 0.00 | — | 0 | 101.87 | PASS |
| 4 | podman | hard | stubborn_teardown | 51.34 | 0.00 | — | 0 | 101.92 | PASS |
| 5 | podman | hard | stubborn_teardown | 51.47 | 0.00 | — | 0 | 101.98 | PASS |
| 6 | podman | hard | stubborn_teardown | 51.17 | 0.00 | — | 0 | 101.69 | PASS |
| 7 | podman | hard | stubborn_teardown | 51.09 | 0.00 | — | 0 | 101.54 | PASS |
| 8 | podman | hard | stubborn_teardown | 40.95 | 0.00 | — | 0 | 101.78 | PASS |
| 9 | podman | hard | stubborn_teardown | 41.22 | 0.00 | — | 0 | 102.08 | PASS |
| 10 | podman | hard | stubborn_teardown | 51.20 | 0.00 | — | 0 | 101.62 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 2 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 3 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 4 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 5 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 6 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 7 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 8 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 9 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |
| 10 | stubborn_teardown | zero observed | 0 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| stubborn_teardown | 10/10 | t_kill_proc_ms | 10 | 40.95 | 51.18 | 51.47 | 51.47 |
| stubborn_teardown | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| stubborn_teardown | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| stubborn_teardown | 10/10 | t_verify_ms | 10 | 101.54 | 101.79 | 102.08 | 102.08 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
