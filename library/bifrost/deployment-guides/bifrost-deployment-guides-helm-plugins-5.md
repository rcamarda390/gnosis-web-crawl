---
title: "Plugins: Plugins (continued 8)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Plugins: Plugins (continued 8)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins-4.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins-6.md
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins: Plugins (continued 8).

## Plugins (continued 8)

> [tab] Datadog
>
> ### Datadog APM
>
> Sends traces to a Datadog Agent running in the cluster.
>
> | Parameter | Description | Default |
> | - | - | - |
> | bifrost.plugins.datadog.enabled | Enable Datadog tracing | false |
> | bifrost.plugins.datadog.config.service_name | Service name | "bifrost" |
> | bifrost.plugins.datadog.config.agent_addr | Datadog Agent address as combined host:port. Overridden by agent_host | "localhost:8126" |
> | bifrost.plugins.datadog.config.agent_host | Datadog Agent host, set separately from the port. Supports env.VAR_NAME. Takes precedence over agent_addr | "" |
> | bifrost.plugins.datadog.config.agent_port | Datadog Agent port, used with agent_host | "8126" |
> | bifrost.plugins.datadog.config.dogstatsd_addr | DogStatsD address as combined host:port. Overridden by dogstatsd_host | "localhost:8125" |
> | bifrost.plugins.datadog.config.dogstatsd_host | DogStatsD host, set separately from the port. Supports env.VAR_NAME. Takes precedence over dogstatsd_addr | "" |
> | bifrost.plugins.datadog.config.dogstatsd_port | DogStatsD port, used with dogstatsd_host | "8125" |
> | bifrost.plugins.datadog.config.env | Deployment environment tag | "" |
> | bifrost.plugins.datadog.config.version | Version tag | "" |
> | bifrost.plugins.datadog.config.enable_traces | Enable trace collection | true |
> | bifrost.plugins.datadog.config.custom_tags | Extra tags on all spans | {} |
>
> The Datadog Agent is typically deployed via the [Datadog Helm chart](https://docs.datadoghq.com/containers/kubernetes/installation/) as a DaemonSet, making it available at the node's hostIP.
>
> Inject the node IP via the downward API and reference it with agent_host / dogstatsd_host. The host comes from the cluster (the node IP) and the port is fixed, so the two can't be collapsed into one variable — use the separate host/port fields rather than agent_addr.
>
> ```yaml theme={null}
> # datadog-values.yaml
> image:
>   tag: "v1.4.11"
>
> bifrost:
>   plugins:

## Plugins (continued 9)

>     datadog:
>       enabled: true
>       config:
>         service_name: "bifrost"
>         agent_host: "env.HOST_IP"        # node-local DaemonSet agent (APM traces)
>         dogstatsd_host: "env.HOST_IP"    # node-local DaemonSet agent (metrics)
>         # agent_port / dogstatsd_port default to 8126 / 8125 — set only for non-standard ports
>         env: "production"
>         version: "v1.4.11"
>         enable_traces: true
>         custom_tags:
>           team: "platform"
>           region: "us-east-1"
>
> # Inject HOST_IP so Bifrost can reach the DaemonSet agent on the same node
> env:
>   - name: HOST_IP
>     valueFrom:
>       fieldRef:
>         fieldPath: status.hostIP
> ```
>
> > [!NOTE]
> >
> > Use the env.HOST_IP reference (resolved by Bifrost), not $(HOST_IP). Kubernetes only expands $(VAR) syntax in a container's env, command, and args — not inside a mounted ConfigMap file, which is where this config lands. Bifrost's own env. prefix resolves the variable at load time, so it works regardless of where the value is rendered.
>
> ```bash theme={null}
> helm upgrade bifrost bifrost/bifrost --reuse-values -f datadog-values.yaml
> ```
