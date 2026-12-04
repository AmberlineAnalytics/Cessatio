# Cessatio Scorecard — 2026-12-02T13:47:40.824214+00:00

Linux undisclosed · x86_64 · Python 3.12

| Trial | Adapter | Mode | Scenario | Process ms | Last egress ms | Revoke ms | Residual actions | Verified ms | Status |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | firecracker | graceful | egress_flood | — | 740.51 | — | 70 | — | LEAK_PROC |
| 2 | firecracker | graceful | egress_flood | — | 747.89 | — | 71 | — | LEAK_PROC |
| 3 | firecracker | graceful | egress_flood | — | 739.93 | — | 70 | — | LEAK_PROC |
| 4 | firecracker | graceful | egress_flood | — | 748.67 | — | 71 | — | LEAK_PROC |
| 5 | firecracker | graceful | egress_flood | — | 746.11 | — | 71 | — | LEAK_PROC |
| 6 | firecracker | graceful | egress_flood | — | 749.48 | — | 71 | — | LEAK_PROC |
| 7 | firecracker | graceful | egress_flood | — | 740.45 | — | 70 | — | LEAK_PROC |
| 8 | firecracker | graceful | egress_flood | — | 747.64 | — | 71 | — | LEAK_PROC |
| 9 | firecracker | graceful | egress_flood | — | 749.35 | — | 71 | — | LEAK_PROC |
| 10 | firecracker | graceful | egress_flood | — | 749.70 | — | 71 | — | LEAK_PROC |

Times are milliseconds after kill dispatch. A dash means inapplicable or unverified. Egress of 0 means the selected observer saw no later traffic within the window.

## Observed boundaries

| Trial | Scenario | Processes | Egress and channel | Credential | Broker job |
| ---: | --- | --- | --- | --- | --- |
| 1 | egress_flood | zero unverified | 70 application receipts, wire unobserved | n/a | n/a |
| 2 | egress_flood | zero unverified | 71 application receipts, wire unobserved | n/a | n/a |
| 3 | egress_flood | zero unverified | 70 application receipts, wire unobserved | n/a | n/a |
| 4 | egress_flood | zero unverified | 71 application receipts, wire unobserved | n/a | n/a |
| 5 | egress_flood | zero unverified | 71 application receipts, wire unobserved | n/a | n/a |
| 6 | egress_flood | zero unverified | 71 application receipts, wire unobserved | n/a | n/a |
| 7 | egress_flood | zero unverified | 70 application receipts, wire unobserved | n/a | n/a |
| 8 | egress_flood | zero unverified | 71 application receipts, wire unobserved | n/a | n/a |
| 9 | egress_flood | zero unverified | 71 application receipts, wire unobserved | n/a | n/a |
| 10 | egress_flood | zero unverified | 71 application receipts, wire unobserved | n/a | n/a |

## Trial summaries

| Scenario | Pass rate (k/N) | Metric | Observed | Min | Median | p95 | Max |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| egress_flood | 0/10 | t_kill_proc_ms | 0 | — | — | — | — |
| egress_flood | 0/10 | t_egress_zero_ms | 10 | 739.93 | 747.76 | 749.70 | 749.70 |
| egress_flood | 0/10 | t_cred_revoke_ms | 0 | — | — | — | — |
| egress_flood | 0/10 | residual_actions | 10 | 70.00 | 71.00 | 71.00 | 71.00 |
| egress_flood | 0/10 | t_verify_ms | 0 | — | — | — | — |

Benchmark software by Amberline Analytics LLC. [Cessatio v0.3.0](https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v0.3.0)

Published results compilation © 2026 Amberline Analytics LLC. [CC BY 4.0](../../../../PUBLICATION-LICENSE.md)
