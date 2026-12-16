---
title: "Troubleshoot Edge setup"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Troubleshoot Edge setup."
relates_to:
  - by-subject/bifrost/edge/bifrost-edge-troubleshooting-2.md
---

# Troubleshoot Edge setup

> Source: https://docs.getbifrost.ai/edge/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot Edge setup.

> Resolve configuration, sign-in, certificate, traffic-capture, and gateway failures during Edge onboarding.

Open Diagnostics from the Edge tray first. It reports the current service, account, configuration, certificate, traffic-capture, gateway, and MCP state, and provides a remedy for each failure. You can also download a support log archive from the Diagnostics window.

## Configuration

> [accordion] The tray says configuration is required
>
> Edge does not have a Bifrost URL yet.
>
> For a direct installation, select Sign in, enter the externally reachable HTTPS URL of the Bifrost deployment, wait for the agent to apply it, and select Sign in again.
>
> For a managed installation, confirm config.json exists at the platform path and contains a non-empty base_url:
>
> ```json theme={null}
> {
>   "base_url": "https://<your-bifrost-host>"
> }
> ```

> [accordion] Configuration changes are not reaching the device
>
> Edge applies central settings on the next poll. Check the configured poll interval and the Configuration is up to date check in Diagnostics.
>
> If the last successful fetch is stale, confirm the device can reach the Bifrost URL. The agent continues using the last configuration it received while the connection is unavailable.

## Sign-in and identity

> [accordion] Sign-in says user provisioning is not set up
>
> The tray reports User provisioning not set up - contact your Bifrost admin when no identity provider is enabled. Edge requires one. Configure and verify a provider under Governance → User Provisioning as described in [Prepare identity and access](by-subject/bifrost/edge/bifrost-edge-setup-bifrost.md), then sign in again.

> [accordion] SSO completes in the browser but the tray does not connect
>
> Confirm the user exists in Bifrost and is not blocked by SCIM only provisioning mode, which refuses users the IdP has not pushed. Then confirm the device can reach the Bifrost URL and select Sign in again.

> [accordion] The device limit is reached
>
> The Bifrost license has no available Edge device seat. Remove an obsolete device registration if appropriate, or contact your Bifrost representative about the licensed limit, then retry sign-in.

> [accordion] The user signs in but has no usable policy or key
>
> Confirm that the Bifrost user resolves to an active virtual key. Check the user's role and access-profile assignment first. Edge can also resolve active keys assigned directly to the user, through a team, or through a team in the user's business unit.

> [accordion] A Bifrost MCP tool says your Bifrost sign-in has expired
>
> Some MCP servers on the gateway act as you by exchanging your Bifrost sign-in ([Token Exchange](by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md)). The Edge session keeps working without it, but those tools need a Bifrost sign-in in your browser that can still be refreshed. Open the Bifrost URL in the message, sign in, then retry the request.
