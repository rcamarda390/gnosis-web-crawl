---
title: "What is a tailnet?: Management"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailnet.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use What is a tailnet?: Management."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet.md
---

# What is a tailnet?

> Source: https://tailscale.com/docs/concepts/tailnet.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What is a tailnet?: Management.

## Management

You (or [another user with the correct permission][docs-roles]) can find and manage tailnet settings through the admin console. The admin console lists all devices and users within the tailnet and provides access to tailnet-wide settings and configurations. Some settings include [access control][docs-access-control] policies, [DNS][docs-dns] settings, and authentication settings.

You can also manage your tailnet in other ways. For example, you can:

* Add entire subnets to your tailnet with [subnet routers][docs-subnets].

* Route traffic with [exit nodes][docs-exit-nodes].

* Route and manage application-specific traffic with [app connectors][docs-app-connectors].

* Set up [high availability][docs-high-availability] features.

* Configure network and application based access policies using [grants][docs-grants].

* Control how traffic routes through your tailnet using [via][docs-via].

* Increase security with features like [Tailnet Lock][docs-tailnet-lock].

* Manage [logging, streaming, and events][docs-log-events].

Tailnets also support [sharing][docs-sharing] features. You can [invite][docs-invite-any-user] users to your tailnet or share specific devices with them. Sharing and invites let you securely share internal services with other Tailscale users, including those outside your organization (such as [contractors][docs-acl-contractor-example]). Individuals can also share resources like a personal Minecraft server with friends while maintaining network security. You can create access control policies to manage what an invited user can do in your tailnet.

In addition to sharing and invites, you can leverage features like [Tailscale Serve][docs-tailscale-serve] and [Tailscale Funnel][docs-tailscale-funnel] to temporarily share access to specific services running on a device in your tailnet.

[co-pricing]: /pricing

[docs-100.x-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-access-control]: /docs/features/access-control

## Management (cont. 1)

[docs-acl-contractor-example]: /docs/reference/examples/acls#share-access-with-a-contractor

[docs-app-connectors]: /docs/features/app-connectors

[docs-device-connectivity]: /docs/reference/device-connectivity

[docs-dns]: /docs/reference/dns-in-tailscale

[docs-enabling-https]: /docs/how-to/set-up-https-certificates

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-grants]: /docs/features/access-control/grants

[docs-high-availability]: /docs/how-to/set-up-high-availability

[docs-invite-any-user]: /docs/features/sharing/how-to/invite-any-user

[docs-log-events]: /docs/features/logging

[docs-magicdns]: /docs/features/magicdns

[docs-roles]: /docs/reference/user-roles

[docs-security-hardening]: /docs/reference/best-practices/security

[docs-sharing]: /docs/features/sharing

[docs-sso-github]: /docs/integrations/identity/github

[docs-sso-google-workspace]: /docs/integrations/google-sync

[docs-sso-microsoft]: /docs/integrations/identity/entra

[docs-sso-okta]: /docs/integrations/identity/okta

[docs-subnets]: /docs/features/subnet-routers

[docs-tags]: /docs/features/tags

[docs-tailnet-lock]: /docs/features/tailnet-lock

[docs-tailnet-name-default-tailnet-name]: /docs/concepts/tailnet-name#tailnet-dns-name

[docs-tailnet-name]: /docs/concepts/tailnet-name

[docs-tailscale-funnel]: /docs/features/tailscale-funnel

[docs-tailscale-serve]: /docs/features/tailscale-serve

[docs-reserved-ip-addresses]: /docs/reference/reserved-ip-addresses

[docs-via]: /docs/features/access-control/grants/grants-via
