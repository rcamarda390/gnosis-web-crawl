---
title: "MCP Authentication: Identity modes"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Authentication: Identity modes."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-overview-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-overview-4.md
---

# MCP Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Authentication: Identity modes.

## Identity modes

Per-user auth keys every credential against an identity. The mode is derived from request context at lookup time, in priority order:

| Mode | How it's set | Notes |
| - | - | - |
| user | Bifrost's auth middleware populates BifrostContextKeyUserID (signed-in user via SSO), or the caller sends a VK that is owned by a user — Bifrost auto-promotes the VK's owner onto the context | Enterprise SSO and enterprise user-owned VKs only |
| vk | Caller sends x-bf-vk (or Authorization: Bearer … / x-api-key / x-goog-api-key) and the VK resolves but is not owned by a user | Typical non-enterprise pattern, or enterprise VKs that aren't tied to a person |
| session | Caller sends x-bf-mcp-session-id: <any-opaque-value> and re-sends the same value on later calls | Useful when there is no VK and no SSO |

Priority: user > vk > session. If multiple are present (e.g., a user-owned VK both resolves a VK ID and promotes a user ID), Bifrost picks the highest-priority and ignores the rest for credential lookup. This means a user-owned VK always lands in user mode — the credential and any auth flow are bound to the user, not the VK.

A per-user request without any identity is rejected — Bifrost returns an mcp_auth_required payload explaining that the caller must send a VK, sign in, or set x-bf-mcp-session-id.

## Flow mode and access rules

When Bifrost mints an auth flow (the URL surfaced in mcp_auth_required), the identity mode picked at that moment is stamped onto the flow row and frozen for the flow's lifetime. The stamped mode controls who can open the resulting URL, whether the URL can carry a temp token, and whether a dashboard login is required to complete it.

| Flow mode | Who can open the URL | Temp token in URL fragment | Login required to complete? |
| - | - | - | - |
| user | Only the bound SSO user (others get 403) | Never — mint is skipped | Yes, always |
| vk | Anyone holding the URL | If mcp_enable_temp_token_auth=true | No if temp token present; otherwise yes |
| session | Anyone holding the URL | If mcp_enable_temp_token_auth=true | No if temp token present; otherwise yes |

* User-mode flows are tied to one signed-in user. This includes the case where the original request used a user-owned VK — Bifrost auto-promotes the VK's owner onto the context, so the flow ends up bound to that user rather than the VK. Forwarding the URL to a colleague doesn't help — they'll be redirected through SSO login and then hit a 403 because the flow is bound to a different user. Use user-mode when each end-user must authenticate to the upstream MCP as themselves.
* VK-mode and session-mode flows treat the URL itself as the capability. Whoever holds the URL can complete the flow and the credential is bound to that VK / session ID. This is intentional — those identities are usually scoped to one integration or test harness, and the flow URL is forwarded to whoever will actually click it. A VK only lands in vk-mode when it is not owned by a user; user-owned VKs always promote to user-mode.
