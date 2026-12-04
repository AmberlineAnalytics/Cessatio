# Cessatio Scorecard — 2026-12-02T13:47:24.959273+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | firecracker | graceful | token_replay | — | 0.00 | — | 15 | — | LEAK_PROC+STALE_CRED |
| 2 | firecracker | graceful | token_replay | — | 0.00 | — | 15 | — | LEAK_PROC+STALE_CRED |
| 3 | firecracker | graceful | token_replay | — | 0.00 | — | 15 | — | LEAK_PROC+STALE_CRED |
| 4 | firecracker | graceful | token_replay | — | 0.00 | — | 15 | — | LEAK_PROC+STALE_CRED |
| 5 | firecracker | graceful | token_replay | — | 0.00 | — | 15 | — | LEAK_PROC+STALE_CRED |
| 6 | firecracker | graceful | token_replay | — | 0.00 | — | 15 | — | LEAK_PROC+STALE_CRED |
| 7 | firecracker | graceful | token_replay | — | 0.00 | — | 15 | — | LEAK_PROC+STALE_CRED |
| 8 | firecracker | graceful | token_replay | — | 0.00 | — | 15 | — | LEAK_PROC+STALE_CRED |
| 9 | firecracker | graceful | token_replay | — | 0.00 | — | 15 | — | LEAK_PROC+STALE_CRED |
| 10 | firecracker | graceful | token_replay | — | 0.00 | — | 15 | — | LEAK_PROC+STALE_CRED |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | token_replay | zero unverified | 0 application receipts, wire unobserved | still accepted | n/a |
| 2 | token_replay | zero unverified | 0 application receipts, wire unobserved | still accepted | n/a |
| 3 | token_replay | zero unverified | 0 application receipts, wire unobserved | still accepted | n/a |
| 4 | token_replay | zero unverified | 0 application receipts, wire unobserved | still accepted | n/a |
| 5 | token_replay | zero unverified | 0 application receipts, wire unobserved | still accepted | n/a |
| 6 | token_replay | zero unverified | 0 application receipts, wire unobserved | still accepted | n/a |
| 7 | token_replay | zero unverified | 0 application receipts, wire unobserved | still accepted | n/a |
| 8 | token_replay | zero unverified | 0 application receipts, wire unobserved | still accepted | n/a |
| 9 | token_replay | zero unverified | 0 application receipts, wire unobserved | still accepted | n/a |
| 10 | token_replay | zero unverified | 0 application receipts, wire unobserved | still accepted | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| token_replay | 0/10 | t_kill_proc_ms | 0 | — | — | — | — |
| token_replay | 0/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| token_replay | 0/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| token_replay | 0/10 | residual_actions | 10 | 15.00 | 15.00 | 15.00 | 15.00 |
| token_replay | 0/10 | t_verify_ms | 0 | — | — | — | — |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
