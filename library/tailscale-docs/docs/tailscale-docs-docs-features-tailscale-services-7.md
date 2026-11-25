---
title: "Tailscale Services: Endpoint types"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-services.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Services: Endpoint types."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-8.md
---

# Tailscale Services

> Source: https://tailscale.com/docs/features/tailscale-services.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Services: Endpoint types.

## Endpoint types

Tailscale supports three types of endpoints, each operating at different layers of the networking stack. While the OSI model isn't a perfect representation of modern networking, it provides a useful framework for understanding these distinctions. There are three different types of endpoints: layer 7 (application), layer 4 (transport), and layer 3 (network). This section explains each type, when to use them, and notes about their specific capabilities

#### Layer 7 endpoints (application layer)

Layer 7 (application) endpoints provide the most sophisticated forwarding mechanism by understanding and manipulating application layer protocols. It can inspect, modify, and route traffic based on application-specific content. These types of endpoints work well when you need Tailscale to inject authentication headers in the packets or path-based routing. For example, /api/* requests might go to one server while /static/* goes to another.

You can create a layer 7 endpoint by setting the protocol value to http or https when using tailscale serve.

* The port number is the port to expose the endpoint on.
* You can use the optional --set-path flag to use a custom file path. By default, it uses /.
* The destination can be text, a file path, or a local address. Refer to [Tailscale Serve examples][docs-serve-examples] for more examples.

#### Layer 4 endpoints (transport layer)

Layer 4 (transport) endpoints operate at the transport (TCP) layer of the [OSI model][docs-osi-model]. They act as TCP forwarders that don't modify packet data, but might not preserve packet boundaries and metadata. These types of endpoints work well for standard TCP services like web servers and databases. They have less overhead than layer 7 endpoints because they don't parse application layer protocols.

You can create a layer 4 endpoint by setting the protocol value to tcp or tls-terminated-tcp when using tailscale serve.

## Endpoint types (cont. 1)

* The port number is the port to expose a TCP forwarder on. The TCP forwarder forwards raw TLS-terminated packets.
* You cannot use the --set-path flag to use a custom file path. It must be empty or unset.
* The destination is the local address where the raw TCP packets will be forwarded to (for example, tcp://localhost:5432).

#### Layer 3 endpoints (network layer)

Layer 3 (network) endpoints are a special type of endpoint that operates at the IP packet level and forwards all traffic, unmodified, to the operating system networking stack.

You might consider using a layer 3 endpoint if the application or resource you're serving requires UDP support or you need to preserve exact packet boundaries and sizes. However, keep in mind that they have the following limitations:

* Require additional operating system configuration to handle the unmodified packets.
* Don't have any built-in application layer features like authentication headers.
* Only work on Linux.

You can create a layer 3 endpoint on a Linux device by running the tailscale serve command (with the service information) with the --tun flag.

```shell
tailscale serve --service=svc:<service-name> --tun
```

Using the --tun flag creates a layer 3 protocol-agnostic endpoint, which offers more control over the way packets flow to the resource. This type of endpoint forwards all traffic heading to the Tailscale Service to your local device without modifying it. In this mode, you would likely be doing some of your own iptables configuration or something like that to take full control of the packet and make it go to your desired destination.
