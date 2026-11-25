---
title: "Tailscale quickstart: IT admins"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/quickstart.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale quickstart: IT admins."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-quickstart.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-quickstart-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-quickstart-4.md
---

# Tailscale quickstart

> Source: https://tailscale.com/docs/how-to/quickstart.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale quickstart: IT admins.

## IT admins

* Manage the authentication and authorization of SSH connections in your tailnet using [Tailscale SSH][docs-tailscale-ssh].
* Integrate Tailscale deployments on [AWS][docs-aws-reference-architecture] and [Azure][docs-azure-reference-architecture].
* Control device and user access to your third-party applications without requiring any end-user configuration using [app connectors][docs-app-connectors].
* Control what users can access in their Tailscale client using [system policies][docs-mdm-keys].
* Use [Tailscale SSH session recording][docs-tailscale-ssh-session-recording] to stream recordings of Tailscale SSH sessions from the destination node to a recorder node in your tailnet.
* Automate aspects of your Tailscale network using the [Tailscale API][docs-api].
* Share resources with users or trusted tailnets outside your domain using [node sharing][docs-sharing].
* Administer a computer remotely and lock down your [connections to a Microsoft Remote Desktop Protocol (RDP) server][docs-secure-rdp-windows].

## Personal users

* Connect an [Apple TV][docs-appletv] to your tailnet for viewing your media server files, use your Apple TV as an [exit node][docs-exit-nodes] to route traffic through your home internet connection when you're away, or choose an exit node to route your Apple TV's traffic through.
* Receive files from a [network attached storage][docs-nas] (NAS) server using FTP, and access media files from players such as VLC, Plex, and JellyFin.
* Implement DNS-based ad blocking for your tailnet using [Control D][docs-control-d], [NextDNS][docs-nextdns] or a [Pi-hole][docs-pi-hole] server.
* Share files between your own devices, even across operating systems, with [Taildrop][docs-taildrop].
* Host a private server for you and your peers to play [Minecraft][docs-minecraft] or chat on IRC.

## Troubleshooting and support

Visit our [Support][co-support] page to read common questions and answers, file bugs, request new features, observe Tailscale's operational status, or engage directly with our Support team.

Here are some links that provide assistance for common inquiries:

* [Troubleshooting guide][docs-troubleshooting]
* [Production best practices][docs-production-best-practices]
* [Security best practices][docs-security-hardening]
* [Using Tailscale with your firewall][docs-firewalls]

[bl-how-nat-traversal-works]: /blog/how-nat-traversal-works

[co-home]: /

[co-pricing]: /pricing

[co-support]: /contact/support

[docs-access-control]: /docs/features/access-control

[docs-acls]: /docs/features/access-control/acls

[docs-api]: /docs/reference/tailscale-api

[docs-app-connectors]: /docs/features/app-connectors

[docs-appletv]: /docs/install/appletv

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-aws-reference-architecture]: /docs/reference/reference-architectures/aws

[docs-azure-reference-architecture]: /docs/reference/reference-architectures/azure

[docs-cloud-server]: /docs/cloud-server

[docs-control-d]: /docs/integrations/control-d

[docs-device-add]: /docs/features/access-control/device-management/how-to/set-up

[docs-docker]: /docs/features/containers/docker

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-firewalls]: /docs/integrations/firewalls

[docs-funnel]: /docs/features/tailscale-funnel

[docs-grants]: /docs/features/access-control/grants

[docs-installation]: /docs/install

[docs-invite-any-user]: /docs/features/sharing/how-to/invite-any-user

[docs-invite-team-members]: /docs/features/sharing/how-to/invite-team-members

[docs-ip-and-dns-addresses]: /docs/concepts/ip-and-dns-addresses

[docs-kubernetes]: /docs/kubernetes

[docs-local-team-server]: /docs/concepts/local-team-server

[docs-log-mesh-traffic]: /docs/features/logging

[docs-machine-names-rename]: /docs/concepts/machine-names#renaming-a-machine
