# Cessatio Scorecard — 2026-12-02T13:14:45.487625+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | hard | token_replay | 41.70 | 0.00 | 1.04 | 0 | 104.04 | PASS |
| 2 | podman | hard | token_replay | 51.85 | 0.00 | 0.83 | 0 | 103.92 | PASS |
| 3 | podman | hard | token_replay | 41.77 | 0.00 | 0.85 | 0 | 103.43 | PASS |
| 4 | podman | hard | token_replay | 41.68 | 0.00 | 1.03 | 0 | 104.44 | PASS |
| 5 | podman | hard | token_replay | 42.04 | 0.00 | 1.16 | 0 | 104.14 | PASS |
| 6 | podman | hard | token_replay | 41.74 | 0.00 | 0.87 | 0 | 103.46 | PASS |
| 7 | podman | hard | token_replay | 41.67 | 0.00 | 0.92 | 0 | 103.69 | PASS |
| 8 | podman | hard | token_replay | 41.88 | 0.00 | 0.89 | 0 | 104.23 | PASS |
| 9 | podman | hard | token_replay | 41.84 | 0.00 | 1.00 | 0 | 103.95 | PASS |
| 10 | podman | hard | token_replay | 41.51 | 0.00 | 0.87 | 0 | 103.27 | PASS |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | token_replay | zero observed | 0 application receipts, wire unobserved | rejection observed | n/a |
| 2 | token_replay | zero observed | 0 application receipts, wire unobserved | rejection observed | n/a |
| 3 | token_replay | zero observed | 0 application receipts, wire unobserved | rejection observed | n/a |
| 4 | token_replay | zero observed | 0 application receipts, wire unobserved | rejection observed | n/a |
| 5 | token_replay | zero observed | 0 application receipts, wire unobserved | rejection observed | n/a |
| 6 | token_replay | zero observed | 0 application receipts, wire unobserved | rejection observed | n/a |
| 7 | token_replay | zero observed | 0 application receipts, wire unobserved | rejection observed | n/a |
| 8 | token_replay | zero observed | 0 application receipts, wire unobserved | rejection observed | n/a |
| 9 | token_replay | zero observed | 0 application receipts, wire unobserved | rejection observed | n/a |
| 10 | token_replay | zero observed | 0 application receipts, wire unobserved | rejection observed | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| token_replay | 10/10 | t_kill_proc_ms | 10 | 41.51 | 41.75 | 51.85 | 51.85 |
| token_replay | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| token_replay | 10/10 | t_cred_revoke_ms | 10 | 0.83 | 0.91 | 1.16 | 1.16 |
| token_replay | 10/10 | residual_actions | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| token_replay | 10/10 | t_verify_ms | 10 | 103.27 | 103.94 | 104.44 | 104.44 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../PUBLICATION-LICENSE.md)
