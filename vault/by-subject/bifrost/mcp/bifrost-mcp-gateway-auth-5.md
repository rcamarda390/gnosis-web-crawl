---
title: "Gateway Authentication: Token rejected after issuer change"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Gateway Authentication: Token rejected after issuer change."
relates_to: ["bifrost-mcp-gateway-auth", "bifrost-mcp-gateway-auth-4"]
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Gateway Authentication: Token rejected after issuer change.

## Token rejected after issuer change

**Symptom:** Previously issued tokens fail validation after changing `issuer_url`.
**Cause:** The `iss` claim in existing tokens no longer matches the configured issuer.
**Fix:** Clients reconnect to obtain tokens with the new issuer.

## Save rejected with "issuer\_url must be set"

**Symptom:** Switching `mcp_server_auth_mode` to `both` or `oauth` is rejected with a 400 mentioning `issuer_url`.
**Cause:** `issuer_url` is required whenever discovery is enabled; see the warning above.
**Fix:** Set `oauth2_server_config.issuer_url` to Bifrost's stable public URL in the same request.

***

## Next Steps

* **[Bifrost as an MCP Gateway](./gateway)** — Expose aggregated tools to external MCP clients.
* **[MCP Sessions](./sessions)** — Inspect and manage per-user credentials for upstream servers.
* **[Virtual Keys](../features/governance/virtual-keys)** — Govern budgets, rate limits, and tool scope for the identities behind grants.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
