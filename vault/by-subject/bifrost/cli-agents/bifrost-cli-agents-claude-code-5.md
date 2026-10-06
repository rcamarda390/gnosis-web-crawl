---
title: "Claude Code: When you need an identity header"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Claude Code: When you need an identity header."
relates_to: ["bifrost-cli-agents-claude-code", "bifrost-cli-agents-claude-code-4", "bifrost-cli-agents-claude-code-6"]
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Claude Code: When you need an identity header.

## When you need an identity header

For setups that only use **global MCPs** (auth type `none`, `headers`, or `oauth`), Claude Code can connect to `/mcp` without any header and get the full global tool set. Identity headers only become load-bearing when **per-user MCPs** (`per_user_oauth` or `per_user_headers`) are in the mix — and even then the connection itself still succeeds; only tool calls into the per-user server return an error until an identity is present.

For a per-user-headers MCP without identity, the tool call returns:

```
per-user headers for <mcp-name> requires an identity: send a Virtual Key (x-bf-vk),
authenticate as a user, or set x-bf-mcp-session-id to any opaque string you'll
re-send on subsequent calls
```

Bifrost recognizes three [identity modes](/mcp/auth/overview#identity-modes):

| Mode | Header | When to use |
| - | - | - |
| `user` | Enterprise SSO (attached by auth middleware), or a user-owned VK | Enterprise SSO setups |
| `vk` | `Authorization: Bearer <vk>` (or `X-Api-Key` / `x-bf-vk`) | Typical Claude Code pattern |
| `session` | `x-bf-mcp-session-id: <opaque-string>` (must be re-sent on every call) | No VK and no SSO available |

<Warning>
  Session-mode (`x-bf-mcp-session-id` only) requires `enforce_auth_on_inference=false` on the Bifrost client config. With enforcement on, every request must carry a valid VK — session-only requests are rejected before identity resolution even runs.
</Warning>

You can attach a VK even when you don't strictly need per-user auth — it's how Bifrost scopes tool filtering and governance per caller.

## Recommended: disable auto tool injection

When the same Claude Code instance routes inference through Bifrost's LLM gateway **and** connects to `/mcp`, the same tool can reach the model twice — once because the LLM gateway auto-injects every configured MCP tool, and once because Claude Code's own MCP client discovers it via `/mcp`. Bifrost auto-dedupes tools for Claude Code specifically, but turning the inject toggle off is still recommended — it cleanly separates the two paths and matches what other MCP-host clients expect.

See [Recommended: disable auto tool injection](/mcp/overview#recommended-disable-auto-tool-injection) for the toggle.

## Verifying

Run `/mcp` inside Claude Code. `bifrost` should appear as connected with a tool count next to it. The same panel surfaces reconnect, re-authenticate, and disconnect actions.
