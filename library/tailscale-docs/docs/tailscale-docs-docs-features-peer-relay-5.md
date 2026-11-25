---
title: "Tailscale Peer Relays: Static endpoints"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/peer-relay.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Peer Relays: Static endpoints."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-peer-relay.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-peer-relay-4.md
---

# Tailscale Peer Relays

> Source: https://tailscale.com/docs/features/peer-relay.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Peer Relays: Static endpoints.

## Static endpoints

You can use the --relay-server-static-endpoints flag with the [tailscale set][docs-tailscale-cli-set] command to specify one or more additional static endpoints for the peer relay to advertise to other tailnet devices. Doing so is useful in network environments where users use port forwarding or users use load balancers like AWS Network Load Balancer ([NLB][xt-aws-nlb]). In these scenarios, the peer relay might not automatically discover all possible endpoints because it can't send outbound endpoint discovery packets over all possible paths.

It accepts a comma-separated list of ip:port pairs (or an empty string to not advertise any static endpoints). Each ip:port pair corresponds to an additional endpoint that the peer relay advertises to other tailnet devices.

```shell
tailscale set --relay-server-port=<port> --relay-server-static-endpoints="<ip-address-1>:<port>,<ip-address-2>:<port>"
```

For example, to configure the peer relay to advertise two additional static endpoints ([2001:db8::1]:40000 and 192.0.2.2:40000), you would run the following command:

```shell
tailscale set --relay-server-port=40000 --relay-server-static-endpoints="[2001:db8::1]:40000,192.0.2.2:40000"
```

[ar-peer-relay-device-requirements]: #peer-relay-device-requirements

[ar-security-and-access-control]: #security-and-access-control

[ar-static-endpoints]: #static-endpoints

[ar-step-1]: #step-1

[docs-access-control]: /docs/features/access-control

[docs-connection-types]: /docs/reference/connection-types

[docs-derp-servers]: /docs/reference/derp-servers

[docs-device-connectivity]: /docs/reference/device-connectivity

[docs-grant-app-capabilities]: /docs/features/access-control/grants/grants-app-capabilities

[docs-grants]: /docs/features/access-control/grants

[docs-ipsets]: /docs/features/tailnet-policy-file/ip-sets

[docs-tags]: /docs/features/tags

[docs-tailnet]: /docs/concepts/tailnet

[docs-tailscale-api]: /docs/reference/tailscale-api

## Static endpoints (cont. 1)

[docs-tailscale-cli-ping]: /docs/reference/tailscale-cli#ping

[docs-tailscale-cli-set]: /docs/reference/tailscale-cli#set

[docs-tailscale-cli-status]: /docs/reference/tailscale-cli#status

[docs-visual-editor]: /docs/features/visual-editor

[xt-aws-nlb]: https://aws.amazon.com/elasticloadbalancing/network-load-balancer/
