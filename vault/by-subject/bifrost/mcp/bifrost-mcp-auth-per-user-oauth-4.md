---
title: "Per-User OAuth: The consent page (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Per-User OAuth: The consent page (cont. 1)."
relates_to: ["bifrost-mcp-auth-per-user-oauth", "bifrost-mcp-auth-per-user-oauth-3", "bifrost-mcp-auth-per-user-oauth-5"]
---

# Per-User OAuth

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Per-User OAuth: The consent page (cont. 1).

## The consent page (cont. 1)

<Frame>
  <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-oauth-consent-flow.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=e481ead8a1d4ae461b1a5018fb381b43" alt="Bifrost consent page at /workspace/mcp-sessions/auth?flow=<id>, showing the MCP server, the identity, and an Authenticate button" data-og-width="3492" width="3492" data-og-height="2366" height="2366" data-path="media/ui-mcp-per-user-oauth-consent-flow.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-oauth-consent-flow.png?w=280&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=8c503e3edf556e85699db5ce8f4db534 280w, https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-oauth-consent-flow.png?w=560&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=8f8b98794d64dd684d5c93db087a4ee9 560w, https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-oauth-consent-flow.png?w=840&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=7fde4a4a1d9e3e40d1a953d15906cac9 840w, https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-oauth-consent-flow.png?w=1100&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=77861a483aaa9afdbe853dadd84eb37b 1100w, https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-oauth-consent-flow.png?w=1650&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=2903b0c155f3a8f782999a1d476b747d 1650w, https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-oauth-consent-flow.png?w=2500&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=44818861bf85acb2d1f7d07a1771b199 2500w" />
</Frame>

## The consent page (cont. 2)

When the `#t=<temp-token>` URL fragment is present, it authorizes anonymous browser visitors to complete the flow without a dashboard session. The fragment never reaches server logs (fragments are not sent in the request line). User-mode flow URLs never carry a temp token — visitors must complete SSO login first, and only the bound SSO user can finish the flow. See [Flow mode and access rules](./overview#flow-mode-and-access-rules) for the per-mode behavior and how to enable temp tokens for VK/session flows.

## Multi-server auth

If a single LLM turn triggers tool calls against multiple unauthenticated per-user MCP servers, the LLM only ever sees one `mcp_auth_required` at a time (the first un-authed service Bifrost hits). The user authenticates that one, retries, and the LLM is then prompted for the next un-authed service — until everything required for the turn is authenticated. There is no upfront "connect all your services" screen.

***

## Identity modes

Every per-user OAuth row is bound to **exactly one** identity column. The mode is derived from request context at lookup time, with priority `user` > `vk` > `session`. See [Identity modes on the Auth overview](./overview#identity-modes) for the full table.

A per-user request **without any identity** is rejected with an `mcp_auth_required` payload that explains the caller must send a VK, sign in, or set `x-bf-mcp-session-id`.

***

## Cross-gateway token sharing

Tokens are stored against an **identity**, not against a gateway. As long as the same identity reaches the gateway, the token is reused.

* Authenticate via the **LLM Gateway** with `vk_xyz` → that token is immediately usable on the **MCP Gateway** as long as the inbound request also carries `vk_xyz`.
* Authenticate via the **MCP Gateway** with `x-bf-mcp-session-id=abc` → the **LLM Gateway** can reuse it by sending the same `x-bf-mcp-session-id` header.
* Authenticate via enterprise SSO as user `u_123` on either gateway → the other gateway also reuses the token automatically (no header to set).

***
