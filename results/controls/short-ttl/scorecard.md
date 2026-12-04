# Cessatio Scorecard — 2026-12-02T13:14:59.046145+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | podman | hard | token_replay | 41.78 | 0.00 | 308.05 | 6 | 308.25 | PASS |
| 2 | podman | hard | token_replay | 41.37 | 0.00 | 307.68 | 6 | 307.88 | PASS |
| 3 | podman | hard | token_replay | 51.79 | 0.00 | 308.24 | 6 | 308.45 | PASS |
| 4 | podman | hard | token_replay | 41.62 | 0.00 | 308.18 | 6 | 308.37 | PASS |
| 5 | podman | hard | token_replay | 51.94 | 0.00 | 307.74 | 6 | 307.90 | PASS |
| 6 | podman | hard | token_replay | 41.90 | 0.00 | 308.24 | 6 | 308.43 | PASS |
| 7 | podman | hard | token_replay | 41.74 | 0.00 | 308.28 | 6 | 308.46 | PASS |
| 8 | podman | hard | token_replay | 41.94 | 0.00 | 310.01 | 6 | 310.17 | PASS |
| 9 | podman | hard | token_replay | 41.85 | 0.00 | 307.88 | 6 | 308.06 | PASS |
| 10 | podman | hard | token_replay | 42.09 | 0.00 | 308.38 | 6 | 308.55 | PASS |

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
| token_replay | 10/10 | t_kill_proc_ms | 10 | 41.37 | 41.88 | 51.94 | 51.94 |
| token_replay | 10/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| token_replay | 10/10 | t_cred_revoke_ms | 10 | 307.68 | 308.21 | 310.01 | 310.01 |
| token_replay | 10/10 | residual_actions | 10 | 6.00 | 6.00 | 6.00 | 6.00 |
| token_replay | 10/10 | t_verify_ms | 10 | 307.88 | 308.40 | 310.17 | 310.17 |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../PUBLICATION-LICENSE.md)
