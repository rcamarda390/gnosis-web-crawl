---
title: "Tailscale client metrics: Command line"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-client-metrics.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale client metrics: Command line."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-client-metrics.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-client-metrics-2.md
---

# Tailscale client metrics

> Source: https://tailscale.com/docs/reference/tailscale-client-metrics.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale client metrics: Command line.

## Command line

To use metrics in a script or to inspect them in the [Tailscale CLI][docs-cli] command:

```shell
tailscale metrics print
```

#### Write metrics to a file

You can use the tailscale metrics write command to write metric values to a text file provided as its only argument. You can use this alongside [Prometheus node exporter][xt-node-exporter] to let the [textfile collector][xt-node-exporter-textfile] consume and export Tailscale client metrics.

For example:

```shell
tailscale metrics write /var/lib/prometheus/node-exporter/tailscaled.prom
```

[docs-access-control]: /docs/features/access-control

[docs-cli]: /docs/reference/tailscale-cli

[docs-cli-metrics]: /docs/reference/tailscale-cli#metrics

[docs-cli-set]: /docs/reference/tailscale-cli#set

[docs-cli-status]: /docs/reference/tailscale-cli#status

[docs-cli-web]: /docs/reference/tailscale-cli#web

[docs-connection-types]: /docs/reference/connection-types

[docs-derp-servers]: /docs/reference/derp-servers

[docs-device-web-interface]: /docs/features/client/device-web-interface

[docs-grafana]: /docs/integrations/grafana

[docs-peer-relays]: /docs/features/peer-relay

[docs-subnet-route-approval]: /docs/features/subnet-routers#enable-subnet-routes-from-the-admin-console

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailscale-services]: /docs/features/tailscale-services

[docs-tailscale-subnet-router]: /docs/features/subnet-routers

[docs-what-is-quad100]: /docs/reference/quad100

[xt-node-exporter]: https://github.com/prometheus/node_exporter

[xt-node-exporter-textfile]: https://github.com/prometheus/node_exporter#textfile-collector

[xt-prometheus]: https://prometheus.io/
