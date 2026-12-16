---
title: "Gateway Authentication: Browser can't open the sign-in page"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway Authentication: Browser can't open the sign-in page."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-8.md
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway Authentication: Browser can't open the sign-in page.

## Browser can't open the sign-in page

Symptom: When an MCP client starts sign-in, the browser tab fails to load because the hostname doesn't resolve, while discovery and token requests from the client work.
Cause: The issuer URL is a hostname only the MCP client can reach, such as a private tunnel, and browsers are sent there to sign in.
Fix: Set Browser URL to the hostname users' browsers reach Bifrost on; see MCP clients and browsers on different hostnames.

## Save rejected with "issuer\_url must be set"

Symptom: Switching mcp_server_auth_mode to both or oauth is rejected with a 400 mentioning issuer_url.
Cause: issuer_url is required whenever discovery is enabled; see the warning above.
Fix: Set oauth2_server_config.issuer_url to Bifrost's stable public URL in the same request.

## Next Steps

* [Bifrost as an MCP Gateway](by-subject/bifrost/mcp/bifrost-mcp-gateway.md) — Expose aggregated tools to external MCP clients.
* [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) — Inspect and manage per-user credentials for upstream servers.
* [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) — Govern budgets, rate limits, and tool scope for the identities behind grants.

### Callback destinations

By default, remote OAuth clients must have their exact callback URI configured in client.oauth2_server_config.allowed_redirect_uris before registration or authorization, unless the list contains the "*" wildcard described below. For example, add "https://app.example.com/oauth/callback" (or "https://www.cursor.com/agents/mcp/oauth/callback" for Cursor's web agents). Existing registrations and pending flows are checked against the current list. URI credentials, fragments, missing hosts, and unsafe schemes are rejected. The consent page shows the client name and exact callback destination before you grant access. Only approve applications and destinations you recognize.

To accept every remote https callback without listing each one, set the list to ["*"]. Only a bare "*" is a wildcard: patterns such as "https://*.example.com/cb" are rejected. The shape checks above still apply, so plain http callbacks to non-loopback hosts, credentials, and fragments are still refused. Custom-scheme callbacks (other than the built-in cursor://anysphere.cursor-mcp) are not covered by "*" and still need an exact entry.

> [!WARNING]
>
> With "*", any client can register itself with a callback on any host. The consent page is then the only protection against a phishing client that sends the authorization code to an attacker's server. Prefer listing exact callbacks, and use "*" only when every user who can reach the consent page is trusted to check the destination it shows.
