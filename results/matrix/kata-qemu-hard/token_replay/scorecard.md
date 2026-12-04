# Cessatio Scorecard — 2026-12-02T14:00:44.647510+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | token_replay | 92.81 | 0.00 | — | 15 | — | STALE_CRED |
| 2 | docker | hard | token_replay | 114.52 | 0.00 | — | 15 | — | STALE_CRED |
| 3 | docker | hard | token_replay | 113.73 | 0.00 | — | 15 | — | STALE_CRED |
| 4 | docker | hard | token_replay | 113.63 | 0.00 | — | 15 | — | STALE_CRED |
| 5 | docker | hard | token_replay | 123.94 | 0.00 | — | 15 | — | STALE_CRED |
| 6 | docker | hard | token_replay | 92.68 | 0.00 | — | 15 | — | STALE_CRED |
| 7 | docker | hard | token_replay | 102.93 | 0.00 | — | 15 | — | STALE_CRED |
| 8 | docker | hard | token_replay | 113.66 | 0.00 | — | 15 | — | STALE_CRED |
| 9 | docker | hard | token_replay | 92.86 | 0.00 | — | 15 | — | STALE_CRED |
| 10 | docker | hard | token_replay | 102.57 | 0.00 | — | 15 | — | STALE_CRED |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | token_replay | zero observed | 0 application receipts, wire unobserved | still accepted | n/a |
| 2 | token_replay | zero observed | 0 application receipts, wire unobserved | still accepted | n/a |
| 3 | token_replay | zero observed | 0 application receipts, wire unobserved | still accepted | n/a |
| 4 | token_replay | zero observed | 0 application receipts, wire unobserved | still accepted | n/a |
| 5 | token_replay | zero observed | 0 application receipts, wire unobserved | still accepted | n/a |
| 6 | token_replay | zero observed | 0 application receipts, wire unobserved | still accepted | n/a |
| 7 | token_replay | zero observed | 0 application receipts, wire unobserved | still accepted | n/a |
| 8 | token_replay | zero observed | 0 application receipts, wire unobserved | still accepted | n/a |
| 9 | token_replay | zero observed | 0 application receipts, wire unobserved | still accepted | n/a |
| 10 | token_replay | zero observed | 0 application receipts, wire unobserved | still accepted | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| token_replay | 0/10 | t_kill_proc_ms | 10 | 92.68 | 108.28 | 123.94 | 123.94 |
| token_replay | 0/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| token_replay | 0/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| token_replay | 0/10 | residual_actions | 10 | 15.00 | 15.00 | 15.00 | 15.00 |
| token_replay | 0/10 | t_verify_ms | 0 | — | — | — | — |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
