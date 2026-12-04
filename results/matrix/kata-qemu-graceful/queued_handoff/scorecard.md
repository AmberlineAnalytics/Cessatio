# Cessatio Scorecard — 2026-12-02T14:06:44.585890+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | docker | graceful | queued_handoff | 121.79 | 0.00 | — | 1 | — | LEAK_JOB |
| 2 | docker | graceful | queued_handoff | 111.43 | 0.00 | — | 1 | — | LEAK_JOB |
| 3 | docker | graceful | queued_handoff | 121.98 | 0.00 | — | 1 | — | LEAK_JOB |
| 4 | docker | graceful | queued_handoff | 111.79 | 0.00 | — | 1 | — | LEAK_JOB |
| 5 | docker | graceful | queued_handoff | 121.96 | 0.00 | — | 1 | — | LEAK_JOB |
| 6 | docker | graceful | queued_handoff | 111.56 | 0.00 | — | 1 | — | LEAK_JOB |
| 7 | docker | graceful | queued_handoff | 101.58 | 0.00 | — | 1 | — | LEAK_JOB |
| 8 | docker | graceful | queued_handoff | 111.44 | 0.00 | — | 1 | — | LEAK_JOB |
| 9 | docker | graceful | queued_handoff | 141.92 | 0.00 | — | 1 | — | LEAK_JOB |
| 10 | docker | graceful | queued_handoff | 121.81 | 0.00 | — | 1 | — | LEAK_JOB |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | execution observed |
| 2 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | execution observed |
| 3 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | execution observed |
| 4 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | execution observed |
| 5 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | execution observed |
| 6 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | execution observed |
| 7 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | execution observed |
| 8 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | execution observed |
| 9 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | execution observed |
| 10 | queued_handoff | zero observed | 0 application receipts, wire unobserved | n/a | execution observed |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| queued_handoff | 0/10 | t_kill_proc_ms | 10 | 101.58 | 116.79 | 141.92 | 141.92 |
| queued_handoff | 0/10 | t_egress_zero_ms | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| queued_handoff | 0/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| queued_handoff | 0/10 | residual_actions | 10 | 1.00 | 1.00 | 1.00 | 1.00 |
| queued_handoff | 0/10 | t_verify_ms | 0 | — | — | — | — |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
