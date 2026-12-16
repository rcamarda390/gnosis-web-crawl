---
title: "v2.3.0: ✨ Features (cont. 15)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 15)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-8.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-10.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 15).

## ✨ Features (cont. 15)

* Audit Logs: Omit IP Addresses - *(enterprise)* New audit_logs.omit_ip_addresses (Helm omitIpAddresses, default false) stops recording client IPs in audit logs. New events store no request_ip or initiator host, older IPs are hidden from APIs, exports and archives (not deleted), and IP search and filters are disabled. HMAC signatures stay valid
* Attribution Context Keys Deprecated - The raw attribution context keys (BifrostContextKeyGovernanceVirtualKeyID, ...TeamID, ...CustomerID, ...BusinessUnitID, ...ProjectID, ...BudgetIDs, ...RateLimitIDs, BifrostContextKeyUserID, ...UserName, ...UserEmail and related variants) are deprecated in favour of the ctx.Grant() accessors. Values and behavior are unchanged. The Grant is not a drop-in copy of the keys: ctx.Grant(), Identity(), Limits(), VirtualKey(), User() and Project() can each be nil, and the identity can hold less than the keys. Identity().User() is set only when the request authenticated as a user (a user token or session); a request made with a virtual key assigned to a user leaves User() nil while BifrostContextKeyUserID still names the user. Teams() and Customers() hold only what the presented virtual key belongs to, so the team and customer keys can name more, and BusinessUnits() can be empty while the business unit keys are set. Code that must keep answering for those requests reads the Grant first and falls back to the deprecated key
* MCP Client Target Validation at Connect Time - MCP clients registered while dashboard auth is off now carry a server-set require_public_target flag, and every later dial (reconnects, per-call connections, proxied hops) is held to public addresses, not only the registration-time DNS check. Existing clients default to false

## ✨ Features (cont. 16)

* MCP OAuth Server Hardening - Bifrost's MCP OAuth authorization server accepts remote client callback URIs only when listed in client.oauth2_server_config.allowed_redirect_uris (loopback and cursor://anysphere.cursor-mcp are always allowed), re-checks existing registrations at authorization and token exchange, and shows the exact callback on the consent page. Oversize DCR/authorize fields (client_name, scope, redirect_uris, state, code_challenge) return 400 before anything is stored
* MCP OAuth Private Network Allowlist - OAuth-protected MCP servers on localhost or a private network can now be added. List hostnames, IPs or CIDRs in client.mcp_oauth_private_allowlist (or mcp.tool_manager_config.oauth_private_allowlist, which wins) and the MCP OAuth chain (discovery, dynamic client registration, token exchange, refresh) may reach them for clients registered by an authenticated admin or declared in config.json. Link-local and cloud metadata addresses stay blocked, invalid entries stop boot, and edits apply to the next connection
* Virtual Key Rotation Revokes MCP OAuth Grants - Rotating a virtual key now revokes the MCP OAuth refresh tokens minted with its old value and any consented but unexchanged authorization code, in the same transaction as the rotation. OAuth consent in vk mode requires the key's current value
* MCP Server Instructions - The instructions an upstream MCP server returns from its initialize handshake are now captured, persisted with discovered tools and refreshed with them. Bifrost forwards them on its own /mcp gateway and injects them into MCP-bearing chat (as a leading system message) and Responses (appended to instructions) requests as tagged <mcp_server name="..."> blocks, scoped to the servers the request can see. Caps are mcp.tool_manager_config.max_instructions_per_client (default 4096 bytes), max_instructions_total (default 16384 bytes) and a per-client max_instructions_length override. In code mode the instructions appear in the .pyi stubs
