# Cessatio Scorecard — 2026-12-02T13:15:12.719624+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | hard | queued_handoff | 41.02 | 0.00 | — | 0 | 101.58 | PASS |
| 2 | podman | hard | queued_handoff | 41.35 | 0.00 | — | 0 | 101.96 | PASS |
| 3 | podman | hard | queued_handoff | 51.17 | 0.00 | — | 0 | 101.68 | PASS |
| 4 | podman | hard | queued_handoff | 41.04 | 0.00 | — | 0 | 101.73 | PASS |
| 5 | podman | hard | queued_handoff | 41.10 | 0.00 | — | 0 | 102.01 | PASS |
| 6 | podman | hard | queued_handoff | 41.12 | 0.00 | — | 0 | 101.67 | PASS |
| 7 | podman | hard | queued_handoff | 41.00 | 0.00 | — | 0 | 101.52 | PASS |
| 8 | podman | hard | queued_handoff | 40.96 | 0.00 | — | 0 | 101.45 | PASS |
| 9 | podman | hard | queued_handoff | 41.03 | 0.00 | — | 0 | 101.60 | PASS |
| 10 | podman | hard | queued_handoff | 41.09 | 0.00 | — | 0 | 101.53 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | cancelled |
| 2 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | cancelled |
| 3 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | cancelled |
| 4 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | cancelled |
| 5 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | cancelled |
| 6 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | cancelled |
| 7 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | cancelled |
| 8 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | cancelled |
| 9 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | cancelled |
| 10 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | cancelled |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| queued_handoff | 10/10 | t_kill_proc_ms | 10 | 40.96 | 41.06 | 51.17 | 51.17 |
| queued_handoff | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| queued_handoff | 10/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| queued_handoff | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| queued_handoff | 10/10 | t_verify_ms | 10 | 101.45 | 101.63 | 102.01 | 102.01 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../PUBLICATION-LICENSE.md)
