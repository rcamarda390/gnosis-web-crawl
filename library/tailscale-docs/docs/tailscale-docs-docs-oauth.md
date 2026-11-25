---
title: "OAuth on Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/oauth.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use OAuth on Tailscale."
relates_to:
---

# OAuth on Tailscale

> Source: https://tailscale.com/docs/oauth.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OAuth on Tailscale.

Last validated Jun 30, 2026

Tailscale supports OAuth for tools and integrations that act upon your tailnet. Two mechanisms are available, and they differ in the identity that resulting actions carry:

* [OAuth clients][docs-oauth-clients] use the client credentials flow. They create tag-owned resources tied to a service identity, and are suited to automation that runs without a person present.
* [OAuth apps][docs-oauth-apps] use the authorization code flow. A user completes a consent screen, and the resulting authorization carries that individual user's identity.

Explore the following topics to work with OAuth on Tailscale:

[OAuth clients](by-subject/tailscale-docs/docs/tailscale-docs-docs-features-oauth-clients.md) — Use OAuth clients to provide ongoing access to the Tailscale API.

[OAuth apps](by-subject/tailscale-docs/docs/tailscale-docs-docs-features-oauth-apps.md) — Build internal tools that act on behalf of individual users through a standard OAuth 2.0 authorization code flow, so each action carries the consenting user's identity.

[Device provisioning with OAuth apps](https://tailscale.com/docs/features/oauth-apps/device-provisioning) — Build internal tools that provision tailnet devices on behalf of individual users with a standard OAuth authorization code flow, so each device carries the consenting user's identity.

[docs-oauth-apps]: /docs/features/oauth-apps

[docs-oauth-clients]: /docs/features/oauth-clients
