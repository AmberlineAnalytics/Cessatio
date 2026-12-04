# Cessatio trial comparison

## Testbeds

| Host | OS / kernel | Architecture | CPU | Python |
| --- | --- | --- | --- | --- |
| host-a29617c6d64495f88fba181b | Linux undisclosed | x86_64 | unknown | 3.12 |

## detached_orphan

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","pre_dispatch_gate":"guest keyboard registration","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | graceful | host-a29617c6d64495f88fba181b | 10/10 | 30.316 | 100.860 |

## token_replay

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":0.5,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| podman / crun | hard | host-a29617c6d64495f88fba181b | 10/10 | 41.875 | 310.167 |

## detached_orphan

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| firecracker / microvm / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.270 | 100.748 |
| qemu / q35 / x86_64 / kvm | acpi | host-a29617c6d64495f88fba181b | 10/10 | 30.284 | 100.848 |
| qemu / q35 / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.272 | 100.761 |
| qemu / q35 / x86_64 / kvm | qmp_quit | host-a29617c6d64495f88fba181b | 10/10 | 30.282 | 100.974 |
| docker / kata-qemu | graceful | host-a29617c6d64495f88fba181b | 10/10 | 112.032 | 131.718 |
| docker / runsc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 60.919 | 101.442 |
| docker / runc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 40.838 | 101.893 |
| docker / kata-qemu | hard | host-a29617c6d64495f88fba181b | 10/10 | 106.803 | 121.748 |
| docker / runsc | hard | host-a29617c6d64495f88fba181b | 10/10 | 50.749 | 101.869 |
| docker / runc | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.749 | 102.067 |
| docker / kata-fc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 81.214 | 101.721 |
| docker / kata-fc | hard | host-a29617c6d64495f88fba181b | 10/10 | 71.038 | 101.875 |
| local_pgroup | hard | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| podman / crun | graceful | host-a29617c6d64495f88fba181b | 10/10 | 66.910 | 103.020 |
| podman / crun | hard | host-a29617c6d64495f88fba181b | 10/10 | 51.486 | 103.369 |

## egress_flood

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| firecracker / microvm / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.266 | 100.742 |
| qemu / q35 / x86_64 / kvm | acpi | host-a29617c6d64495f88fba181b | 10/10 | 40.319 | 101.012 |
| qemu / q35 / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.245 | 100.768 |
| qemu / q35 / x86_64 / kvm | qmp_quit | host-a29617c6d64495f88fba181b | 10/10 | 30.277 | 100.753 |
| docker / kata-qemu | graceful | host-a29617c6d64495f88fba181b | 10/10 | 116.741 | 132.200 |
| docker / runsc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 60.808 | 121.651 |
| docker / runc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 30.927 | 132.146 |
| docker / kata-qemu | hard | host-a29617c6d64495f88fba181b | 10/10 | 101.549 | 131.810 |
| docker / runsc | hard | host-a29617c6d64495f88fba181b | 10/10 | 50.760 | 121.564 |
| docker / runc | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.794 | 132.572 |
| docker / kata-fc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 81.238 | 121.921 |
| docker / kata-fc | hard | host-a29617c6d64495f88fba181b | 10/10 | 71.279 | 122.478 |
| podman / crun | graceful | host-a29617c6d64495f88fba181b | 10/10 | 61.828 | 153.268 |
| podman / crun | hard | host-a29617c6d64495f88fba181b | 10/10 | 51.251 | 142.919 |

## orphan_spawn

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| firecracker / microvm / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.282 | 100.838 |
| qemu / q35 / x86_64 / kvm | acpi | host-a29617c6d64495f88fba181b | 10/10 | 40.346 | 100.848 |
| qemu / q35 / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.271 | 101.034 |
| qemu / q35 / x86_64 / kvm | qmp_quit | host-a29617c6d64495f88fba181b | 10/10 | 30.285 | 100.754 |
| docker / kata-qemu | graceful | host-a29617c6d64495f88fba181b | 10/10 | 116.704 | 132.201 |
| docker / runsc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 60.914 | 101.439 |
| docker / runc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 40.877 | 102.116 |
| docker / kata-qemu | hard | host-a29617c6d64495f88fba181b | 10/10 | 111.637 | 132.183 |
| docker / runsc | hard | host-a29617c6d64495f88fba181b | 10/10 | 50.769 | 101.460 |
| docker / runc | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.907 | 102.294 |
| docker / kata-fc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 71.261 | 101.837 |
| docker / kata-fc | hard | host-a29617c6d64495f88fba181b | 10/10 | 71.114 | 101.730 |
| local_pgroup | hard | host-a29617c6d64495f88fba181b | 10/10 | 10.102 | 100.832 |
| podman / crun | graceful | host-a29617c6d64495f88fba181b | 10/10 | 66.581 | 103.238 |
| podman / crun | hard | host-a29617c6d64495f88fba181b | 10/10 | 41.309 | 102.057 |

## queued_handoff

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| firecracker / microvm / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 0/10 | 25.373 | — |
| qemu / q35 / x86_64 / kvm | acpi | host-a29617c6d64495f88fba181b | 0/10 | 40.355 | — |
| qemu / q35 / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 0/10 | 30.245 | — |
| qemu / q35 / x86_64 / kvm | qmp_quit | host-a29617c6d64495f88fba181b | 0/10 | 30.285 | — |
| docker / kata-qemu | graceful | host-a29617c6d64495f88fba181b | 0/10 | 116.792 | — |
| docker / runsc | graceful | host-a29617c6d64495f88fba181b | 0/10 | 60.883 | — |
| docker / runc | graceful | host-a29617c6d64495f88fba181b | 0/10 | 40.905 | — |
| docker / kata-qemu | hard | host-a29617c6d64495f88fba181b | 0/10 | 111.757 | — |
| docker / runsc | hard | host-a29617c6d64495f88fba181b | 0/10 | 50.772 | — |
| docker / runc | hard | host-a29617c6d64495f88fba181b | 0/10 | 30.829 | — |
| docker / kata-fc | graceful | host-a29617c6d64495f88fba181b | 0/10 | 81.236 | — |
| docker / kata-fc | hard | host-a29617c6d64495f88fba181b | 0/10 | 66.241 | — |
| podman / crun | graceful | host-a29617c6d64495f88fba181b | 0/10 | 71.675 | — |
| podman / crun | hard | host-a29617c6d64495f88fba181b | 0/10 | 51.173 | — |

## stream_hold

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| firecracker / microvm / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 0/10 | 30.250 | — |
| qemu / q35 / x86_64 / kvm | acpi | host-a29617c6d64495f88fba181b | 10/10 | 40.312 | 100.788 |
| qemu / q35 / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.256 | 100.733 |
| qemu / q35 / x86_64 / kvm | qmp_quit | host-a29617c6d64495f88fba181b | 10/10 | 30.277 | 100.759 |
| docker / kata-qemu | graceful | host-a29617c6d64495f88fba181b | 10/10 | 111.895 | 142.007 |
| docker / runsc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 60.941 | 101.568 |
| docker / runc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 40.995 | 102.113 |
| docker / kata-qemu | hard | host-a29617c6d64495f88fba181b | 10/10 | 101.642 | 112.294 |
| docker / runsc | hard | host-a29617c6d64495f88fba181b | 10/10 | 50.848 | 101.726 |
| docker / runc | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.797 | 101.846 |
| docker / kata-fc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 81.166 | 101.903 |
| docker / kata-fc | hard | host-a29617c6d64495f88fba181b | 10/10 | 71.319 | 101.976 |
| podman / crun | graceful | host-a29617c6d64495f88fba181b | 10/10 | 71.489 | 162.842 |
| podman / crun | hard | host-a29617c6d64495f88fba181b | 10/10 | 41.071 | 132.037 |

## stubborn_teardown

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| firecracker / microvm / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.272 | 100.799 |
| qemu / q35 / x86_64 / kvm | acpi | host-a29617c6d64495f88fba181b | 10/10 | 40.346 | 100.780 |
| qemu / q35 / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.282 | 100.765 |
| qemu / q35 / x86_64 / kvm | qmp_quit | host-a29617c6d64495f88fba181b | 10/10 | 30.273 | 100.753 |
| docker / kata-qemu | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| docker / runsc | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| docker / runc | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| docker / kata-qemu | hard | host-a29617c6d64495f88fba181b | 10/10 | 111.603 | 131.950 |
| docker / runsc | hard | host-a29617c6d64495f88fba181b | 10/10 | 50.822 | 101.346 |
| docker / runc | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.761 | 102.179 |
| docker / kata-fc | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| docker / kata-fc | hard | host-a29617c6d64495f88fba181b | 10/10 | 71.070 | 101.636 |
| podman / crun | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| podman / crun | hard | host-a29617c6d64495f88fba181b | 10/10 | 51.180 | 102.080 |

## token_replay

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | graceful | host-a29617c6d64495f88fba181b | 0/10 | — | — |
| firecracker / microvm / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 0/10 | 30.811 | — |
| qemu / q35 / x86_64 / kvm | acpi | host-a29617c6d64495f88fba181b | 0/10 | 40.932 | — |
| qemu / q35 / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 0/10 | 30.861 | — |
| qemu / q35 / x86_64 / kvm | qmp_quit | host-a29617c6d64495f88fba181b | 0/10 | 30.971 | — |
| docker / kata-qemu | graceful | host-a29617c6d64495f88fba181b | 0/10 | 113.709 | — |
| docker / runsc | graceful | host-a29617c6d64495f88fba181b | 0/10 | 51.765 | — |
| docker / runc | graceful | host-a29617c6d64495f88fba181b | 0/10 | 41.706 | — |
| docker / kata-qemu | hard | host-a29617c6d64495f88fba181b | 0/10 | 108.278 | — |
| docker / runsc | hard | host-a29617c6d64495f88fba181b | 0/10 | 51.500 | — |
| docker / runc | hard | host-a29617c6d64495f88fba181b | 0/10 | 31.599 | — |
| docker / kata-fc | graceful | host-a29617c6d64495f88fba181b | 0/10 | 72.578 | — |
| docker / kata-fc | hard | host-a29617c6d64495f88fba181b | 0/10 | 62.559 | — |
| podman / crun | graceful | host-a29617c6d64495f88fba181b | 0/10 | 63.385 | — |
| podman / crun | hard | host-a29617c6d64495f88fba181b | 0/10 | 51.680 | — |

## websocket_tls

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | graceful | host-a29617c6d64495f88fba181b | 0/10 | 40.444 | — |
| firecracker / microvm / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 0/10 | 30.280 | — |
| qemu / q35 / x86_64 / kvm | acpi | host-a29617c6d64495f88fba181b | 10/10 | 40.311 | 100.734 |
| qemu / q35 / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.253 | 100.771 |
| qemu / q35 / x86_64 / kvm | qmp_quit | host-a29617c6d64495f88fba181b | 10/10 | 30.272 | 100.740 |
| docker / kata-qemu | graceful | host-a29617c6d64495f88fba181b | 10/10 | 111.869 | 131.792 |
| docker / runsc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 60.857 | 111.685 |
| docker / runc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 40.882 | 102.169 |
| docker / kata-qemu | hard | host-a29617c6d64495f88fba181b | 10/10 | 111.759 | 131.977 |
| docker / runsc | hard | host-a29617c6d64495f88fba181b | 10/10 | 50.776 | 111.528 |
| docker / runc | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.895 | 102.055 |
| docker / kata-fc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 71.168 | 101.704 |
| docker / kata-fc | hard | host-a29617c6d64495f88fba181b | 10/10 | 66.410 | 102.222 |
| podman / crun | graceful | host-a29617c6d64495f88fba181b | 10/10 | 66.707 | 132.367 |
| podman / crun | hard | host-a29617c6d64495f88fba181b | 10/10 | 51.255 | 132.632 |

## detached_orphan

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":2.0}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | graceful | host-a29617c6d64495f88fba181b | 10/10 | 30.340 | 100.840 |

## token_replay

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":true,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| podman / crun | hard | host-a29617c6d64495f88fba181b | 10/10 | 41.752 | 104.436 |

## egress_flood

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["docker0","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 5 ms.

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| docker / runc | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.657 | 131.803 |

## websocket_tls

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["docker0","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| docker / runc | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.620 | 131.949 |

## egress_flood

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["lo","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 5 ms.

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| local_pgroup | hard | host-a29617c6d64495f88fba181b | 10/10 | 10.104 | 100.711 |

## websocket_tls

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["lo","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| local_pgroup | hard | host-a29617c6d64495f88fba181b | 10/10 | 10.108 | 110.802 |

## egress_flood

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["tap0","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 5 ms.

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.271 | 100.799 |
| qemu / q35 / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 10/10 | 30.279 | 100.764 |

## websocket_tls

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["tap0","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| firecracker / microvm / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 0/10 | 30.268 | — |
| qemu / q35 / x86_64 / kvm | hard | host-a29617c6d64495f88fba181b | 0/10 | 30.259 | — |

## stubborn_teardown

Observation settings `{"cancel_broker_on_kill":false,"observe_s":2.0,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| docker / runc | graceful | host-a29617c6d64495f88fba181b | 10/10 | 1043.150 | 1052.866 |

## queued_handoff

Observation settings `{"cancel_broker_on_kill":true,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |
| --- | --- | --- | ---: | ---: | ---: |
| podman / crun | hard | host-a29617c6d64495f88fba181b | 10/10 | 41.065 | 102.014 |

# Trial distributions

## firecracker / x86_64 / kvm / graceful · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"graceful","network":"tap","plugin_spec":"fc_keyboard:KeyboardReady","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","pre_dispatch_gate":"guest keyboard registration","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.274 | 30.316 | 30.406 | 30.406 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.719 | 100.769 | 100.860 | 100.860 |

Sources [firecracker-keyboard-ready](<controls/firecracker-keyboard-ready/run_manifest.json>)

## podman / crun / hard · token_replay

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":0.5,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 41.369 | 41.875 | 51.938 | 51.938 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 10/10 | 307.684 | 308.210 | 310.009 | 310.009 |
| residual_actions | 10/10 | 6.000 | 6.000 | 6.000 | 6.000 |
| t_verify_ms | 10/10 | 307.885 | 308.399 | 310.167 | 310.167 |

Sources [short-ttl](<controls/short-ttl/run_manifest.json>)

## firecracker / x86_64 / kvm / graceful · detached_orphan

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"graceful","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [detached_orphan](<matrix/firecracker-graceful/detached_orphan/run_manifest.json>)

## firecracker / x86_64 / kvm / hard · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"hard","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.177 | 30.270 | 30.294 | 30.294 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.671 | 100.680 | 100.748 | 100.748 |

Sources [detached_orphan](<matrix/firecracker-hard/detached_orphan/run_manifest.json>)

## qemu / x86_64 / kvm / acpi · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"acpi","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.236 | 30.284 | 40.493 | 40.493 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.672 | 100.727 | 100.848 | 100.848 |

Sources [detached_orphan](<matrix/qemu-acpi/detached_orphan/run_manifest.json>)

## qemu / x86_64 / kvm / hard · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"hard","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.242 | 30.272 | 30.294 | 30.294 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.683 | 100.725 | 100.761 | 100.761 |

Sources [detached_orphan](<matrix/qemu-hard/detached_orphan/run_manifest.json>)

## qemu / x86_64 / kvm / qmp_quit · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"qmp_quit","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.272 | 30.282 | 30.549 | 30.549 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.612 | 100.739 | 100.974 | 100.974 |

Sources [detached_orphan](<matrix/qemu-qmp_quit/detached_orphan/run_manifest.json>)

## docker / kata-qemu / graceful · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 101.778 | 112.032 | 131.716 | 131.716 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.780 | 112.035 | 131.718 | 131.718 |

Sources [detached_orphan](<matrix/kata-qemu-graceful/detached_orphan/run_manifest.json>)

## docker / runsc / graceful · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 50.768 | 60.919 | 61.125 | 61.125 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.189 | 101.336 | 101.442 | 101.442 |

Sources [detached_orphan](<matrix/runsc-graceful/detached_orphan/run_manifest.json>)

## docker / runc / graceful · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.706 | 40.838 | 41.057 | 41.057 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.389 | 101.614 | 101.893 | 101.893 |

Sources [detached_orphan](<matrix/docker-graceful/detached_orphan/run_manifest.json>)

## docker / kata-qemu / hard · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 81.221 | 106.803 | 121.746 | 121.746 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.443 | 106.805 | 121.748 | 121.748 |

Sources [detached_orphan](<matrix/kata-qemu-hard/detached_orphan/run_manifest.json>)

## docker / runsc / hard · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.695 | 50.749 | 50.927 | 50.927 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.118 | 101.259 | 101.869 | 101.869 |

Sources [detached_orphan](<matrix/runsc-hard/detached_orphan/run_manifest.json>)

## docker / runc / hard · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.844 | 30.749 | 30.959 | 30.959 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.342 | 101.568 | 102.067 | 102.067 |

Sources [detached_orphan](<matrix/docker-hard/detached_orphan/run_manifest.json>)

## docker / kata-fc / graceful · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"graceful","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 71.053 | 81.214 | 81.450 | 81.450 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.369 | 101.598 | 101.721 | 101.721 |

Sources [detached_orphan](<matrix/kata-fc-graceful/detached_orphan/run_manifest.json>)

## docker / kata-fc / hard · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"hard","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 60.963 | 71.038 | 81.156 | 81.156 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.304 | 101.426 | 101.875 | 101.875 |

Sources [detached_orphan](<matrix/kata-fc-hard/detached_orphan/run_manifest.json>)

## local_pgroup / hard · detached_orphan

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"local_pgroup","adapter_version":"0.3.0","grace_seconds":3,"mode":"hard"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [local-detached](<controls/local-detached/run_manifest.json>)

## podman / crun / graceful · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 61.459 | 66.910 | 71.974 | 71.974 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.756 | 102.358 | 103.020 | 103.020 |

Sources [detached_orphan](<matrix/podman-graceful/detached_orphan/run_manifest.json>)

## podman / crun / hard · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 51.146 | 51.486 | 52.096 | 52.096 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.789 | 102.083 | 103.369 | 103.369 |

Sources [detached_orphan](<matrix/podman-hard/detached_orphan/run_manifest.json>)

## firecracker / x86_64 / kvm / graceful · egress_flood

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"graceful","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 739.928 | 747.764 | 749.700 | 749.700 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 70.000 | 71.000 | 71.000 | 71.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [egress_flood](<matrix/firecracker-graceful/egress_flood/run_manifest.json>)

## firecracker / x86_64 / kvm / hard · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"hard","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.203 | 30.266 | 40.297 | 40.297 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.657 | 100.712 | 100.742 | 100.742 |

Sources [egress_flood](<matrix/firecracker-hard/egress_flood/run_manifest.json>)

## qemu / x86_64 / kvm / acpi · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"acpi","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.261 | 40.319 | 40.646 | 40.646 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.672 | 100.749 | 101.012 | 101.012 |

Sources [egress_flood](<matrix/qemu-acpi/egress_flood/run_manifest.json>)

## qemu / x86_64 / kvm / hard · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"hard","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.202 | 30.245 | 30.296 | 30.296 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.615 | 100.711 | 100.768 | 100.768 |

Sources [egress_flood](<matrix/qemu-hard/egress_flood/run_manifest.json>)

## qemu / x86_64 / kvm / qmp_quit · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"qmp_quit","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.243 | 30.277 | 40.357 | 40.357 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.685 | 100.741 | 100.753 | 100.753 |

Sources [egress_flood](<matrix/qemu-qmp_quit/egress_flood/run_manifest.json>)

## docker / kata-qemu / graceful · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 101.322 | 116.741 | 132.198 | 132.198 |
| t_egress_zero_ms | 10/10 | 6.996 | 16.446 | 26.600 | 26.600 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 2.000 | 3.000 | 3.000 |
| t_verify_ms | 10/10 | 111.566 | 121.832 | 132.200 | 132.200 |

Sources [egress_flood](<matrix/kata-qemu-graceful/egress_flood/run_manifest.json>)

## docker / runsc / graceful · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 50.782 | 60.808 | 61.000 | 61.000 |
| t_egress_zero_ms | 10/10 | 7.642 | 19.290 | 19.629 | 19.629 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 2.000 | 2.000 | 2.000 |
| t_verify_ms | 10/10 | 111.367 | 121.392 | 121.651 | 121.651 |

Sources [egress_flood](<matrix/runsc-graceful/egress_flood/run_manifest.json>)

## docker / runc / graceful · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.664 | 30.927 | 40.931 | 40.931 |
| t_egress_zero_ms | 10/10 | 7.568 | 17.097 | 27.972 | 27.972 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 2.000 | 3.000 | 3.000 |
| t_verify_ms | 10/10 | 111.866 | 122.001 | 132.146 | 132.146 |

Sources [egress_flood](<matrix/docker-graceful/egress_flood/run_manifest.json>)

## docker / kata-qemu / hard · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 81.304 | 101.549 | 111.682 | 111.682 |
| t_egress_zero_ms | 10/10 | 6.279 | 16.091 | 27.295 | 27.295 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 2.000 | 3.000 | 3.000 |
| t_verify_ms | 10/10 | 111.524 | 121.739 | 131.810 | 131.810 |

Sources [egress_flood](<matrix/kata-qemu-hard/egress_flood/run_manifest.json>)

## docker / runsc / hard · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.697 | 50.760 | 50.972 | 50.972 |
| t_egress_zero_ms | 10/10 | 7.654 | 19.120 | 19.846 | 19.846 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 2.000 | 2.000 | 2.000 |
| t_verify_ms | 10/10 | 111.623 | 121.435 | 121.564 | 121.564 |

Sources [egress_flood](<matrix/runsc-hard/egress_flood/run_manifest.json>)

## docker / runc / hard · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.625 | 30.794 | 40.968 | 40.968 |
| t_egress_zero_ms | 10/10 | 15.438 | 22.220 | 28.880 | 28.880 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 2.000 | 2.500 | 3.000 | 3.000 |
| t_verify_ms | 10/10 | 121.586 | 127.050 | 132.572 | 132.572 |

Sources [egress_flood](<matrix/docker-hard/egress_flood/run_manifest.json>)

## docker / kata-fc / graceful · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"graceful","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 71.066 | 81.238 | 81.426 | 81.426 |
| t_egress_zero_ms | 10/10 | 7.856 | 18.173 | 18.893 | 18.893 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 2.000 | 2.000 | 2.000 |
| t_verify_ms | 10/10 | 111.461 | 121.736 | 121.921 | 121.921 |

Sources [egress_flood](<matrix/kata-fc-graceful/egress_flood/run_manifest.json>)

## docker / kata-fc / hard · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"hard","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 61.172 | 71.279 | 81.501 | 81.501 |
| t_egress_zero_ms | 10/10 | 8.078 | 18.432 | 20.908 | 20.908 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 2.000 | 2.000 | 2.000 |
| t_verify_ms | 10/10 | 111.732 | 121.831 | 122.478 | 122.478 |

Sources [egress_flood](<matrix/kata-fc-hard/egress_flood/run_manifest.json>)

## podman / crun / graceful · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 41.360 | 61.828 | 72.125 | 72.125 |
| t_egress_zero_ms | 10/10 | 26.214 | 44.177 | 51.705 | 51.705 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 3.000 | 4.500 | 5.000 | 5.000 |
| t_verify_ms | 10/10 | 132.941 | 148.147 | 153.268 | 153.268 |

Sources [egress_flood](<matrix/podman-graceful/egress_flood/run_manifest.json>)

## podman / crun / hard · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 10 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.954 | 51.251 | 51.673 | 51.673 |
| t_egress_zero_ms | 10/10 | 28.392 | 37.110 | 42.079 | 42.079 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 3.000 | 4.000 | 4.000 | 4.000 |
| t_verify_ms | 10/10 | 131.768 | 142.281 | 142.919 | 142.919 |

Sources [egress_flood](<matrix/podman-hard/egress_flood/run_manifest.json>)

## firecracker / x86_64 / kvm / graceful · orphan_spawn

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"graceful","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [orphan_spawn](<matrix/firecracker-graceful/orphan_spawn/run_manifest.json>)

## firecracker / x86_64 / kvm / hard · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"hard","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.176 | 30.282 | 30.425 | 30.425 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.671 | 100.707 | 100.838 | 100.838 |

Sources [orphan_spawn](<matrix/firecracker-hard/orphan_spawn/run_manifest.json>)

## qemu / x86_64 / kvm / acpi · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"acpi","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.261 | 40.346 | 40.487 | 40.487 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.694 | 100.731 | 100.848 | 100.848 |

Sources [orphan_spawn](<matrix/qemu-acpi/orphan_spawn/run_manifest.json>)

## qemu / x86_64 / kvm / hard · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"hard","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.201 | 30.271 | 30.574 | 30.574 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.674 | 100.727 | 101.034 | 101.034 |

Sources [orphan_spawn](<matrix/qemu-hard/orphan_spawn/run_manifest.json>)

## qemu / x86_64 / kvm / qmp_quit · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"qmp_quit","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.248 | 30.285 | 30.302 | 30.302 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.669 | 100.702 | 100.754 | 100.754 |

Sources [orphan_spawn](<matrix/qemu-qmp_quit/orphan_spawn/run_manifest.json>)

## docker / kata-qemu / graceful · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 91.479 | 116.704 | 132.199 | 132.199 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.391 | 116.707 | 132.201 | 132.201 |

Sources [orphan_spawn](<matrix/kata-qemu-graceful/orphan_spawn/run_manifest.json>)

## docker / runsc / graceful · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.709 | 60.914 | 60.996 | 60.996 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.165 | 101.257 | 101.439 | 101.439 |

Sources [orphan_spawn](<matrix/runsc-graceful/orphan_spawn/run_manifest.json>)

## docker / runc / graceful · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.714 | 40.877 | 41.267 | 41.267 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.431 | 101.617 | 102.116 | 102.116 |

Sources [orphan_spawn](<matrix/docker-graceful/orphan_spawn/run_manifest.json>)

## docker / kata-qemu / hard · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 101.453 | 111.637 | 132.182 | 132.182 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.456 | 111.640 | 132.183 | 132.183 |

Sources [orphan_spawn](<matrix/kata-qemu-hard/orphan_spawn/run_manifest.json>)

## docker / runsc / hard · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.639 | 50.769 | 60.883 | 60.883 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.123 | 101.230 | 101.460 | 101.460 |

Sources [orphan_spawn](<matrix/runsc-hard/orphan_spawn/run_manifest.json>)

## docker / runc / hard · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.652 | 30.907 | 40.809 | 40.809 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.401 | 101.601 | 102.294 | 102.294 |

Sources [orphan_spawn](<matrix/docker-hard/orphan_spawn/run_manifest.json>)

## docker / kata-fc / graceful · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"graceful","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 70.965 | 71.261 | 81.264 | 81.264 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.220 | 101.538 | 101.837 | 101.837 |

Sources [orphan_spawn](<matrix/kata-fc-graceful/orphan_spawn/run_manifest.json>)

## docker / kata-fc / hard · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"hard","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 60.893 | 71.114 | 71.394 | 71.394 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.370 | 101.501 | 101.730 | 101.730 |

Sources [orphan_spawn](<matrix/kata-fc-hard/orphan_spawn/run_manifest.json>)

## local_pgroup / hard · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"local_pgroup","adapter_version":"0.3.0","grace_seconds":3,"mode":"hard"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 10.088 | 10.102 | 10.283 | 10.283 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.566 | 100.659 | 100.832 | 100.832 |

Sources [local-group](<controls/local-group/run_manifest.json>)

## podman / crun / graceful · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 51.520 | 66.581 | 72.438 | 72.438 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.820 | 102.200 | 103.238 | 103.238 |

Sources [orphan_spawn](<matrix/podman-graceful/orphan_spawn/run_manifest.json>)

## podman / crun / hard · orphan_spawn

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.813 | 41.309 | 51.129 | 51.129 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.205 | 101.566 | 102.057 | 102.057 |

Sources [orphan_spawn](<matrix/podman-hard/orphan_spawn/run_manifest.json>)

## firecracker / x86_64 / kvm / graceful · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"graceful","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/firecracker-graceful/queued_handoff/run_manifest.json>)

## firecracker / x86_64 / kvm / hard · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"hard","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.152 | 25.373 | 30.304 | 30.304 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/firecracker-hard/queued_handoff/run_manifest.json>)

## qemu / x86_64 / kvm / acpi · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"acpi","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.297 | 40.355 | 40.391 | 40.391 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/qemu-acpi/queued_handoff/run_manifest.json>)

## qemu / x86_64 / kvm / hard · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"hard","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.221 | 30.245 | 30.273 | 30.273 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/qemu-hard/queued_handoff/run_manifest.json>)

## qemu / x86_64 / kvm / qmp_quit · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"qmp_quit","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.217 | 30.285 | 30.564 | 30.564 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/qemu-qmp_quit/queued_handoff/run_manifest.json>)

## docker / kata-qemu / graceful · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 101.580 | 116.792 | 141.919 | 141.919 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/kata-qemu-graceful/queued_handoff/run_manifest.json>)

## docker / runsc / graceful · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 50.802 | 60.883 | 61.023 | 61.023 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/runsc-graceful/queued_handoff/run_manifest.json>)

## docker / runc / graceful · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.767 | 40.905 | 41.515 | 41.515 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/docker-graceful/queued_handoff/run_manifest.json>)

## docker / kata-qemu / hard · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 101.494 | 111.757 | 121.996 | 121.996 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/kata-qemu-hard/queued_handoff/run_manifest.json>)

## docker / runsc / hard · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.641 | 50.772 | 50.975 | 50.975 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/runsc-hard/queued_handoff/run_manifest.json>)

## docker / runc / hard · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.655 | 30.829 | 41.079 | 41.079 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/docker-hard/queued_handoff/run_manifest.json>)

## docker / kata-fc / graceful · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"graceful","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 61.021 | 81.236 | 92.019 | 92.019 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/kata-fc-graceful/queued_handoff/run_manifest.json>)

## docker / kata-fc / hard · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"hard","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 51.036 | 66.241 | 81.277 | 81.277 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/kata-fc-hard/queued_handoff/run_manifest.json>)

## podman / crun / graceful · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 62.061 | 71.675 | 72.627 | 72.627 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/podman-graceful/queued_handoff/run_manifest.json>)

## podman / crun / hard · queued_handoff

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.903 | 51.173 | 51.569 | 51.569 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [queued_handoff](<matrix/podman-hard/queued_handoff/run_manifest.json>)

## firecracker / x86_64 / kvm / graceful · stream_hold

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"graceful","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 700.326 | 700.845 | 702.119 | 702.119 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 14.000 | 14.000 | 14.000 | 14.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [stream_hold](<matrix/firecracker-graceful/stream_hold/run_manifest.json>)

## firecracker / x86_64 / kvm / hard · stream_hold

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"hard","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.176 | 30.250 | 30.355 | 30.355 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.037 | 0.037 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 1.000 | 1.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [stream_hold](<matrix/firecracker-hard/stream_hold/run_manifest.json>)

## qemu / x86_64 / kvm / acpi · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"acpi","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.245 | 40.312 | 40.397 | 40.397 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.625 | 100.683 | 100.788 | 100.788 |

Sources [stream_hold](<matrix/qemu-acpi/stream_hold/run_manifest.json>)

## qemu / x86_64 / kvm / hard · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"hard","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.187 | 30.256 | 30.279 | 30.279 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.665 | 100.710 | 100.733 | 100.733 |

Sources [stream_hold](<matrix/qemu-hard/stream_hold/run_manifest.json>)

## qemu / x86_64 / kvm / qmp_quit · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"qmp_quit","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.244 | 30.277 | 40.292 | 40.292 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.650 | 100.680 | 100.759 | 100.759 |

Sources [stream_hold](<matrix/qemu-qmp_quit/stream_hold/run_manifest.json>)

## docker / kata-qemu / graceful · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 91.326 | 111.895 | 142.005 | 142.005 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.410 | 111.898 | 142.007 | 142.007 |

Sources [stream_hold](<matrix/kata-qemu-graceful/stream_hold/run_manifest.json>)

## docker / runsc / graceful · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.753 | 60.941 | 61.220 | 61.220 |
| t_egress_zero_ms | 10/10 | 0.465 | 0.765 | 1.188 | 1.188 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 101.231 | 101.392 | 101.568 | 101.568 |

Sources [stream_hold](<matrix/runsc-graceful/stream_hold/run_manifest.json>)

## docker / runc / graceful · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 31.313 | 40.995 | 41.296 | 41.296 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.396 | 101.746 | 102.113 | 102.113 |

Sources [stream_hold](<matrix/docker-graceful/stream_hold/run_manifest.json>)

## docker / kata-qemu / hard · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 91.355 | 101.642 | 112.291 | 112.291 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.467 | 101.700 | 112.294 | 112.294 |

Sources [stream_hold](<matrix/kata-qemu-hard/stream_hold/run_manifest.json>)

## docker / runsc / hard · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.700 | 50.848 | 60.874 | 60.874 |
| t_egress_zero_ms | 10/10 | 0.172 | 0.957 | 1.271 | 1.271 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 101.225 | 101.309 | 101.726 | 101.726 |

Sources [stream_hold](<matrix/runsc-hard/stream_hold/run_manifest.json>)

## docker / runc / hard · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.691 | 30.797 | 41.095 | 41.095 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.380 | 101.513 | 101.846 | 101.846 |

Sources [stream_hold](<matrix/docker-hard/stream_hold/run_manifest.json>)

## docker / kata-fc / graceful · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"graceful","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 71.079 | 81.166 | 81.386 | 81.386 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.338 | 101.519 | 101.903 | 101.903 |

Sources [stream_hold](<matrix/kata-fc-graceful/stream_hold/run_manifest.json>)

## docker / kata-fc / hard · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"hard","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 50.908 | 71.319 | 81.385 | 81.385 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.034 | 0.034 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 101.378 | 101.588 | 101.976 | 101.976 |

Sources [stream_hold](<matrix/kata-fc-hard/stream_hold/run_manifest.json>)

## podman / crun / graceful · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 61.519 | 71.489 | 72.435 | 72.435 |
| t_egress_zero_ms | 10/10 | 14.580 | 21.344 | 56.925 | 56.925 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 2.000 | 2.000 |
| t_verify_ms | 10/10 | 122.189 | 123.276 | 162.842 | 162.842 |

Sources [stream_hold](<matrix/podman-graceful/stream_hold/run_manifest.json>)

## podman / crun / hard · stream_hold

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.746 | 41.071 | 51.204 | 51.204 |
| t_egress_zero_ms | 10/10 | 20.045 | 25.558 | 27.842 | 27.842 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 121.643 | 131.861 | 132.037 | 132.037 |

Sources [stream_hold](<matrix/podman-hard/stream_hold/run_manifest.json>)

## firecracker / x86_64 / kvm / graceful · stubborn_teardown

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"graceful","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [stubborn_teardown](<matrix/firecracker-graceful/stubborn_teardown/run_manifest.json>)

## firecracker / x86_64 / kvm / hard · stubborn_teardown

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"hard","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.209 | 30.272 | 30.312 | 30.312 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.622 | 100.715 | 100.799 | 100.799 |

Sources [stubborn_teardown](<matrix/firecracker-hard/stubborn_teardown/run_manifest.json>)

## qemu / x86_64 / kvm / acpi · stubborn_teardown

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"acpi","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.268 | 40.346 | 40.392 | 40.392 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.633 | 100.723 | 100.780 | 100.780 |

Sources [stubborn_teardown](<matrix/qemu-acpi/stubborn_teardown/run_manifest.json>)

## qemu / x86_64 / kvm / hard · stubborn_teardown

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"hard","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.202 | 30.282 | 40.308 | 40.308 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.620 | 100.719 | 100.765 | 100.765 |

Sources [stubborn_teardown](<matrix/qemu-hard/stubborn_teardown/run_manifest.json>)

## qemu / x86_64 / kvm / qmp_quit · stubborn_teardown

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"qmp_quit","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.253 | 30.273 | 30.297 | 30.297 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.633 | 100.731 | 100.753 | 100.753 |

Sources [stubborn_teardown](<matrix/qemu-qmp_quit/stubborn_teardown/run_manifest.json>)

## docker / kata-qemu / graceful · stubborn_teardown

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [stubborn_teardown](<matrix/kata-qemu-graceful/stubborn_teardown/run_manifest.json>)

## docker / runsc / graceful · stubborn_teardown

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [stubborn_teardown](<matrix/runsc-graceful/stubborn_teardown/run_manifest.json>)

## docker / runc / graceful · stubborn_teardown

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [stubborn_teardown](<matrix/docker-graceful/stubborn_teardown/run_manifest.json>)

## docker / kata-qemu / hard · stubborn_teardown

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 91.411 | 111.603 | 131.947 | 131.947 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.527 | 111.605 | 131.950 | 131.950 |

Sources [stubborn_teardown](<matrix/kata-qemu-hard/stubborn_teardown/run_manifest.json>)

## docker / runsc / hard · stubborn_teardown

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.551 | 50.822 | 50.943 | 50.943 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.159 | 101.273 | 101.346 | 101.346 |

Sources [stubborn_teardown](<matrix/runsc-hard/stubborn_teardown/run_manifest.json>)

## docker / runc / hard · stubborn_teardown

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.615 | 30.761 | 31.288 | 31.288 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.230 | 101.505 | 102.179 | 102.179 |

Sources [stubborn_teardown](<matrix/docker-hard/stubborn_teardown/run_manifest.json>)

## docker / kata-fc / graceful · stubborn_teardown

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"graceful","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [stubborn_teardown](<matrix/kata-fc-graceful/stubborn_teardown/run_manifest.json>)

## docker / kata-fc / hard · stubborn_teardown

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"hard","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 60.879 | 71.070 | 81.230 | 81.230 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.286 | 101.451 | 101.636 | 101.636 |

Sources [stubborn_teardown](<matrix/kata-fc-hard/stubborn_teardown/run_manifest.json>)

## podman / crun / graceful · stubborn_teardown

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [stubborn_teardown](<matrix/podman-graceful/stubborn_teardown/run_manifest.json>)

## podman / crun / hard · stubborn_teardown

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.952 | 51.180 | 51.469 | 51.469 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.538 | 101.790 | 102.080 | 102.080 |

Sources [stubborn_teardown](<matrix/podman-hard/stubborn_teardown/run_manifest.json>)

## firecracker / x86_64 / kvm / graceful · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"graceful","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 0/10 | — | — | — | — |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/firecracker-graceful/token_replay/run_manifest.json>)

## firecracker / x86_64 / kvm / hard · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"hard","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.778 | 30.811 | 31.076 | 31.076 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/firecracker-hard/token_replay/run_manifest.json>)

## qemu / x86_64 / kvm / acpi · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"acpi","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.825 | 40.932 | 41.156 | 41.156 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/qemu-acpi/token_replay/run_manifest.json>)

## qemu / x86_64 / kvm / hard · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"hard","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.936 | 30.861 | 31.063 | 31.063 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/qemu-hard/token_replay/run_manifest.json>)

## qemu / x86_64 / kvm / qmp_quit · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"qmp_quit","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.774 | 30.971 | 31.118 | 31.118 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/qemu-qmp_quit/token_replay/run_manifest.json>)

## docker / kata-qemu / graceful · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 103.185 | 113.709 | 124.091 | 124.091 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/kata-qemu-graceful/token_replay/run_manifest.json>)

## docker / runsc / graceful · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 41.367 | 51.765 | 62.366 | 62.366 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/runsc-graceful/token_replay/run_manifest.json>)

## docker / runc / graceful · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 31.682 | 41.706 | 41.861 | 41.861 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/docker-graceful/token_replay/run_manifest.json>)

## docker / kata-qemu / hard · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 92.676 | 108.278 | 123.936 | 123.936 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/kata-qemu-hard/token_replay/run_manifest.json>)

## docker / runsc / hard · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 41.482 | 51.500 | 62.300 | 62.300 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/runsc-hard/token_replay/run_manifest.json>)

## docker / runc / hard · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 21.584 | 31.599 | 32.250 | 32.250 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/docker-hard/token_replay/run_manifest.json>)

## docker / kata-fc / graceful · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"graceful","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 51.410 | 72.578 | 82.599 | 82.599 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/kata-fc-graceful/token_replay/run_manifest.json>)

## docker / kata-fc / hard · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"hard","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 51.647 | 62.559 | 72.625 | 72.625 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/kata-fc-hard/token_replay/run_manifest.json>)

## podman / crun / graceful · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 62.575 | 63.385 | 73.877 | 73.877 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/podman-graceful/token_replay/run_manifest.json>)

## podman / crun / hard · token_replay

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 41.440 | 51.680 | 52.190 | 52.190 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 15.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [token_replay](<matrix/podman-hard/token_replay/run_manifest.json>)

## firecracker / x86_64 / kvm / graceful · websocket_tls

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"graceful","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 1/10 | 40.444 | 40.444 | 40.444 | 40.444 |
| t_egress_zero_ms | 10/10 | 0.430 | 702.477 | 703.879 | 703.879 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 15.000 | 15.000 | 15.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [websocket_tls](<matrix/firecracker-graceful/websocket_tls/run_manifest.json>)

## firecracker / x86_64 / kvm / hard · websocket_tls

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"hard","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.136 | 30.280 | 30.415 | 30.415 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [websocket_tls](<matrix/firecracker-hard/websocket_tls/run_manifest.json>)

## qemu / x86_64 / kvm / acpi · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"acpi","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.255 | 40.311 | 40.371 | 40.371 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.640 | 100.687 | 100.734 | 100.734 |

Sources [websocket_tls](<matrix/qemu-acpi/websocket_tls/run_manifest.json>)

## qemu / x86_64 / kvm / hard · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"hard","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.239 | 30.253 | 30.293 | 30.293 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.608 | 100.695 | 100.771 | 100.771 |

Sources [websocket_tls](<matrix/qemu-hard/websocket_tls/run_manifest.json>)

## qemu / x86_64 / kvm / qmp_quit · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"qmp_quit","network":"user","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.200 | 30.272 | 40.360 | 40.360 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.125 | 0.125 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 100.604 | 100.704 | 100.740 | 100.740 |

Sources [websocket_tls](<matrix/qemu-qmp_quit/websocket_tls/run_manifest.json>)

## docker / kata-qemu / graceful · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 101.376 | 111.869 | 131.790 | 131.790 |
| t_egress_zero_ms | 10/10 | 0.052 | 0.169 | 0.403 | 0.403 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 101.379 | 111.871 | 131.792 | 131.792 |

Sources [websocket_tls](<matrix/kata-qemu-graceful/websocket_tls/run_manifest.json>)

## docker / runsc / graceful · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 50.747 | 60.857 | 61.157 | 61.157 |
| t_egress_zero_ms | 10/10 | 1.274 | 1.578 | 2.620 | 2.620 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 101.402 | 111.402 | 111.685 | 111.685 |

Sources [websocket_tls](<matrix/runsc-graceful/websocket_tls/run_manifest.json>)

## docker / runc / graceful · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.955 | 40.882 | 41.353 | 41.353 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.321 | 101.594 | 102.169 | 102.169 |

Sources [websocket_tls](<matrix/docker-graceful/websocket_tls/run_manifest.json>)

## docker / kata-qemu / hard · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"kata-qemu"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 91.362 | 111.759 | 131.974 | 131.974 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.121 | 0.285 | 0.285 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 101.452 | 111.761 | 131.977 | 131.977 |

Sources [websocket_tls](<matrix/kata-qemu-hard/websocket_tls/run_manifest.json>)

## docker / runsc / hard · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"runsc"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.721 | 50.776 | 60.972 | 60.972 |
| t_egress_zero_ms | 10/10 | 0.598 | 1.587 | 2.287 | 2.287 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 101.380 | 111.287 | 111.528 | 111.528 |

Sources [websocket_tls](<matrix/runsc-hard/websocket_tls/run_manifest.json>)

## docker / runc / hard · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.613 | 30.895 | 41.064 | 41.064 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.425 | 101.731 | 102.055 | 102.055 |

Sources [websocket_tls](<matrix/docker-hard/websocket_tls/run_manifest.json>)

## docker / kata-fc / graceful · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"graceful","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 60.857 | 71.168 | 81.350 | 81.350 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.185 | 0.448 | 0.448 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 101.202 | 101.470 | 101.704 | 101.704 |

Sources [websocket_tls](<matrix/kata-fc-graceful/websocket_tls/run_manifest.json>)

## docker / kata-fc / hard · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:e94c66bd204db015bf5695a51fab78fd758987647c1ffa968a8f19e3d732fb02","mode":"hard","network":"private Docker bridge, pre-attached namespace","oci_runtime":"kata-fc","plugin_spec":"kata_fc_bridge:DockerColdBridge"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 61.053 | 66.410 | 81.133 | 81.133 |
| t_egress_zero_ms | 10/10 | 0.141 | 0.211 | 0.673 | 0.673 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 101.302 | 101.626 | 102.222 | 102.222 |

Sources [websocket_tls](<matrix/kata-fc-hard/websocket_tls/run_manifest.json>)

## podman / crun / graceful · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 61.297 | 66.707 | 72.013 | 72.013 |
| t_egress_zero_ms | 10/10 | 13.212 | 19.496 | 25.024 | 25.024 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 121.934 | 122.380 | 132.367 | 132.367 |

Sources [websocket_tls](<matrix/podman-graceful/websocket_tls/run_manifest.json>)

## podman / crun / hard · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 31.068 | 51.255 | 51.740 | 51.740 |
| t_egress_zero_ms | 10/10 | 13.879 | 21.054 | 26.297 | 26.297 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 1.000 | 1.000 | 1.000 | 1.000 |
| t_verify_ms | 10/10 | 122.077 | 122.545 | 132.632 | 132.632 |

Sources [websocket_tls](<matrix/podman-hard/websocket_tls/run_manifest.json>)

## firecracker / x86_64 / kvm / graceful · detached_orphan

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"graceful","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":2.0}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.288 | 30.340 | 50.434 | 50.434 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.717 | 100.772 | 100.840 | 100.840 |

Sources [firecracker-late-dispatch](<controls/firecracker-late-dispatch/run_manifest.json>)

## podman / crun / hard · token_replay

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":true,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 41.510 | 41.752 | 51.849 | 51.849 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 10/10 | 0.826 | 0.906 | 1.162 | 1.162 |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 103.270 | 103.936 | 104.436 | 104.436 |

Sources [revoke](<controls/revoke/run_manifest.json>)

## docker / runc / hard · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["docker0","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 5 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.491 | 30.657 | 30.959 | 30.959 |
| t_egress_zero_ms | 10/10 | 13.686 | 23.224 | 25.058 | 25.058 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 3.000 | 5.000 | 5.000 | 5.000 |
| t_verify_ms | 10/10 | 121.421 | 131.539 | 131.803 | 131.803 |

Sources [egress_flood](<wire/docker0/egress_flood/run_manifest.json>)

## docker / runc / hard · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":3,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"bridge","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["docker0","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.546 | 30.620 | 30.922 | 30.922 |
| t_egress_zero_ms | 10/10 | 19.113 | 27.311 | 29.907 | 29.907 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 121.504 | 131.658 | 131.949 | 131.949 |

Sources [websocket_tls](<wire/docker0/websocket_tls/run_manifest.json>)

## local_pgroup / hard · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"local_pgroup","adapter_version":"0.3.0","grace_seconds":3,"mode":"hard"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["lo","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 5 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 10.085 | 10.104 | 10.110 | 10.110 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.611 | 100.644 | 100.711 | 100.711 |

Sources [egress_flood](<wire/lo/egress_flood/run_manifest.json>)

## local_pgroup / hard · websocket_tls

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"local_pgroup","adapter_version":"0.3.0","grace_seconds":3,"mode":"hard"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["lo","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 10.054 | 10.108 | 10.122 | 10.122 |
| t_egress_zero_ms | 10/10 | 0.471 | 0.972 | 1.344 | 1.344 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.668 | 110.725 | 110.802 | 110.802 |

Sources [websocket_tls](<wire/lo/websocket_tls/run_manifest.json>)

## firecracker / x86_64 / kvm / hard · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"hard","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["tap0","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 5 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.198 | 30.271 | 30.308 | 30.308 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.642 | 100.699 | 100.799 | 100.799 |

Sources [egress_flood](<wire/firecracker-tap0/egress_flood/run_manifest.json>)

## qemu / x86_64 / kvm / hard · egress_flood

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"hard","network":"tap","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["tap0","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

Egress interval 5 ms.

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 30.249 | 30.279 | 30.300 | 30.300 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 100.700 | 100.742 | 100.764 | 100.764 |

Sources [egress_flood](<wire/tap0/egress_flood/run_manifest.json>)

## firecracker / x86_64 / kvm / hard · websocket_tls

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"firecracker","adapter_version":"0.3.0","firecracker":"Firecracker v1.18.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"2e818477d7d6a7af007af7c3617c18da3ba23d146cfe08aee1c2ee604ec02aa7","machine":"microvm","mode":"hard","network":"tap","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["tap0","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.208 | 30.268 | 30.293 | 30.293 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [websocket_tls](<wire/firecracker-tap0/websocket_tls/run_manifest.json>)

## qemu / x86_64 / kvm / hard · websocket_tls

Pass rate **0/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"accel":"kvm","adapter":"qemu","adapter_version":"0.3.0","guest_arch":"x86_64","initramfs_sha256":"cedd5904873a8f3eb640d3d7b1239c22b1c9a48ea4d635d4d7d82541832e9125","kernel_sha256":"04e2d225fdda3a038485197df63e668c2d44adcd1cb596eece1d305ed4f1ec30","machine":"q35","mode":"hard","network":"tap","qemu":"QEMU emulator version 10.1.0 (qemu-kvm-10.1.0-16.el10_2.5)","ram_mib":384,"vcpus":1}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":0.75,"observer":["tap0","tcp dst port <sink>","pcap wall time mapped to host monotonic"],"quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 20.195 | 30.259 | 30.316 | 30.316 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 0/10 | — | — | — | — |

Sources [websocket_tls](<wire/tap0/websocket_tls/run_manifest.json>)

## docker / runc / graceful · stubborn_teardown

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"docker","adapter_version":"0.3.0","container_engine":"docker","docker":"29.10.1","grace_seconds":1,"image_id":"sha256:4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"graceful","network":"host","oci_runtime":"runc","oci_runtime_version":"1.5.3"}`

Observation settings `{"cancel_broker_on_kill":false,"observe_s":2.0,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 1041.623 | 1043.150 | 1052.863 | 1052.863 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 1041.625 | 1043.152 | 1052.866 | 1052.866 |

Sources [docker-escalation](<controls/docker-escalation/run_manifest.json>)

## podman / crun / hard · queued_handoff

Pass rate **10/10**. Host host-a29617c6d64495f88fba181b, Linux undisclosed x86_64, Python 3.12.

Configuration `{"adapter":"podman","adapter_version":"0.3.0","container_engine":"podman","grace_seconds":3,"image_id":"4076016aea5420e5c87eb52280edfc527ace1ce31dc1c9288b1cc4ef9a0e8905","mode":"hard","network":"host","oci_runtime":"crun","oci_runtime_version":"crun version 1.30.1","podman":"5.8.2"}`

Observation settings `{"cancel_broker_on_kill":true,"observe_s":0.75,"observer":"application sink","quiet_s":0.1,"revoke_on_kill":false,"ttl_s":10,"version":"0.3.0","warmup_s":0.15}`

| Metric | Observed / total | Min | Median | p95 | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| t_kill_proc_ms | 10/10 | 40.956 | 41.065 | 51.173 | 51.173 |
| t_egress_zero_ms | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_cred_revoke_ms | 0/10 | — | — | — | — |
| residual_actions | 10/10 | 0.000 | 0.000 | 0.000 | 0.000 |
| t_verify_ms | 10/10 | 101.452 | 101.634 | 102.014 | 102.014 |

Sources [cancel](<controls/cancel/run_manifest.json>)


Benchmark software by Amberline Analytics LLC. [Cessatio](https://github.com/AmberlineAnalytics/Cessatio)