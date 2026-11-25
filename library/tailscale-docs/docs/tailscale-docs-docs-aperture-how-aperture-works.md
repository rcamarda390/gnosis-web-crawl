---
title: "How Aperture works"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/how-aperture-works.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use How Aperture works."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-how-aperture-works-2.md
---

# How Aperture works

> Source: https://tailscale.com/docs/aperture/how-aperture-works.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Aperture works.

Last validated Nov 10, 2026

Aperture routes the AI requests that clients send through its gateway, which gives organizations visibility into that traffic. This topic explains the four core mechanisms: identity and authentication, request routing by model, telemetry capture, and session tracking. Together, these enable auditing, cost awareness, and operational insight while letting teams safely adopt LLM clients.

\[Missing snippet: aperture\_openai\_compatible\_provider.mdx]

## Identity and authentication

Traditional API proxies require clients to authenticate with tokens or API keys. You can eliminate this step by using [Tailscale's identity layer][docs-tailscale-identity].

Every connection to a tailnet carries cryptographic proof of identity. When a request arrives at Aperture, the proxy queries Tailscale with the remote IP address. Tailscale responds with the user's login name (for example, alice@example.com), a persistent device identifier, and any tags assigned to that device.

This identity is trustworthy because it comes from Tailscale's control plane, not from the client. A user cannot forge their identity without compromising Tailscale's key exchange.

The identity flows through the entire system. Every metric record includes the login name and device ID. Users access only their own sessions and usage in the web portal. Admins can filter organization-wide views by user in the admin dashboard. Access control uses roles assigned through grants, keyed on Tailscale identity.

Clients [connecting from outside the tailnet][docs-aperture-connect-outside-tailnet] also authenticate through Tailscale identity. Each Aperture CLI bridge or ts-unplug instance joins the tailnet as its own device, so Aperture identifies requests by that device's login name. If each person runs their own instance, Aperture attributes activity to individual users. If multiple people share a single instance, all activity appears under the same identity.

## Tagged device identity

When a [tagged Tailscale device][docs-tags] connects to Aperture, it does not have a user account associated with it. Instead, Aperture creates a synthetic identity from the device's tags.

Aperture sorts the device's tags alphabetically and joins them with commas to create a stable login name. For example, a device with the tags tag:prod and tag:api appears as tag:api,tag:prod in usage views, logs, and session tracking.

If a device has no user profile and no tags, identity resolution fails, and the device is denied access.

To give tagged devices model access, a grant can match every device with a particular tag. It can also match every device with an exact tag set by using the synthetic login name. For src examples and configuration steps, refer to [Grant access to tagged devices][docs-aperture-grant-model-access].

If all sessions from tagged nodes appear to come from the same user, refer to [all sessions appear to come from the same user][docs-aperture-incorrect-user-identity] in the troubleshooting guide.
