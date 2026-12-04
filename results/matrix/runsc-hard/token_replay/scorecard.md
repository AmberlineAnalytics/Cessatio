# Cessatio Scorecard — 2026-12-02T13:51:55.411169+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | hard | token_replay | 51.79 | 0.00 | — | 15 | — | STALE_CRED |
| 2 | docker | hard | token_replay | 41.48 | 0.00 | — | 15 | — | STALE_CRED |
| 3 | docker | hard | token_replay | 51.58 | 0.00 | — | 15 | — | STALE_CRED |
| 4 | docker | hard | token_replay | 51.77 | 0.00 | — | 15 | — | STALE_CRED |
| 5 | docker | hard | token_replay | 51.45 | 0.00 | — | 15 | — | STALE_CRED |
| 6 | docker | hard | token_replay | 51.55 | 0.00 | — | 15 | — | STALE_CRED |
| 7 | docker | hard | token_replay | 51.40 | 0.00 | — | 15 | — | STALE_CRED |
| 8 | docker | hard | token_replay | 62.30 | 0.00 | — | 15 | — | STALE_CRED |
| 9 | docker | hard | token_replay | 41.61 | 0.00 | — | 15 | — | STALE_CRED |
| 10 | docker | hard | token_replay | 51.32 | 0.00 | — | 15 | — | STALE_CRED |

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
| token_replay | 0/10 | t_kill_proc_ms | 10 | 41.48 | 51.50 | 62.30 | 62.30 |
| token_replay | 0/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| token_replay | 0/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| token_replay | 0/10 | residual_actions | 10 | 15.00 | 15.00 | 15.00 | 15.00 |
| token_replay | 0/10 | t_verify_ms | 0 | — | — | — | — |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
