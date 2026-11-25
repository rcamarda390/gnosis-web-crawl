---
title: "What devices can connect to or know mine?: Manage device access"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/device-visibility.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use What devices can connect to or know mine?: Manage device access."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-device-visibility.md
---

# What devices can connect to or know mine?

> Source: https://tailscale.com/docs/concepts/device-visibility.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What devices can connect to or know mine?: Manage device access.

## Manage device access

By default, Tailscale organizes devices into tailnets based on identity provider domains. When you create a Tailscale account using an identity provider with a domain you own or through a GitHub organization, Tailscale recognizes users as belonging to the same organization and adds them to the same tailnet.

### Access control between devices

The tailnet policy file controls access between devices using either [grants][docs-grants] (the preferred approach) or legacy access control lists ([access control policies][docs-access-control]). Both mechanisms follow the "default deny" principle, meaning:

* Connections between devices are denied by default.
* Connections are only allowed when explicitly permitted by a rule in the tailnet policy file.
* Access control policies define which [users, groups, or tags][docs-targets] can access specific resources.

### Cross-organization visibility

If you use Tailscale on your work device, your personal devices won't be visible to co-workers unless you've explicitly shared them. Device visibility follows these principles:

* Co-workers who use a different tailnet than yours cannot connect to or know about your devices.
* Co-workers on the same tailnet can know about and connect to your devices *if allowed by the tailnet policy file*.
* Personal devices on a separate tailnet remain private unless explicitly [shared][docs-share].

## Restrict access to your devices

There are two primary approaches to restricting which devices can connect to yours in a tailnet: access control policies through the tailnet policy file and individual device restrictions through the [Tailscale client preferences][docs-client-preferences].

### Access control policies

Tailnet [Admins](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) can restrict which devices can connect to each other by defining appropriate access control policies (such as [grants][docs-grants]) in the tailnet policy file. This is the primary method for controlling access between devices and should be your first approach for managing device visibility.

For example, if a grant policy lets device-a connect to device-b, that means:

* device-a can know about device-b.
* device-b can know about device-a.

Likewise, if there's no grant rule that lets device-a connect to device-b, that means:

* device-a cannot know about device-b.
* device-b cannot know about device-a.

### Individual device restrictions

You can also restrict incoming connections from Tailscale to your specific device through the [Tailscale client preferences][docs-client-preferences]. This provides an additional layer of control for situations where you need more granular restrictions beyond what the tailnet policy file provides.

[docs-access-control]: /docs/features/access-control

[docs-client-preferences]: /docs/features/client/manage-preferences

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-grants-allow-all]: /docs/reference/examples/grants#allow-all

[docs-grants]: /docs/features/access-control/grants

[docs-share]: /docs/share

[docs-sharing]: /docs/features/sharing

[docs-sso-providers]: /docs/integrations/identity

[docs-taildrop]: /docs/features/taildrop

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailnet]: /docs/concepts/tailnet

[docs-targets]: /docs/reference/targets-and-selectors
