---
title: "Connect Kubernetes pods to your tailnet using a sidecar: Troubleshooting"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect Kubernetes pods to your tailnet using a sidecar: Troubleshooting."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar-7.md
---

# Connect Kubernetes pods to your tailnet using a sidecar

> Source: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Kubernetes pods to your tailnet using a sidecar: Troubleshooting.

## Troubleshooting

| Issue                                                          | Impact                                                                                                                                                                                                                                        | Fix                                                                                                                                      |
| -------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| --state=mem: or no state configuration                       | Every restart registers a new device. Under load, this floods the control plane and triggers rate limits.                                                                                                                                     | Use TS_KUBE_SECRET with a StatefulSet or TS_STATE_DIR with a persistent volume.                                                      |
| TS_ACCEPT_DNS=true without split DNS for svc.cluster.local | tailscaled replaces /etc/resolv.conf for the entire pod. Cluster service lookups break because CoreDNS is no longer reachable through the default nameserver.                                                                               | Add a split DNS route for svc.cluster.local pointing to your cluster's CoreDNS IP in the admin console.                                |

## Troubleshooting (cont. 1)

| Issue                                                          | Impact                                                                                                                                                                                                                                        | Fix                                                                                                                                      |
| -------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Deployment instead of StatefulSet                              | Pod names are not stable, so TS_KUBE_SECRET=$(POD_NAME) creates orphaned Secrets.                                                                                                                                                           | Use a StatefulSet for stable pod identities.                                                                                             |
| Liveness probe on /healthz or MagicDNS                       | Transient network disruptions cause the probe to fail, triggering a container restart and re-registration. This amplifies outages instead of recovering from them.                                                                            | Do not use /healthz or MagicDNS-based liveness probes. The operator does not configure probes on its proxy containers for this reason. |
