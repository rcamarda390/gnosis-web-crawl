---
title: "Claude Code: FAQs (cont. 2)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Claude Code: FAQs (cont. 2)."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-13.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Claude Code: FAQs (cont. 2).

## FAQs (cont. 2)

> [accordion] A per-user MCP returns an mcp_auth_required URL on first call
>
> Expected behavior for per_user_oauth and per_user_headers MCPs. Open the URL surfaced in the tool result — for OAuth flows it points at the upstream provider's consent page; for headers flows it points at a Bifrost form to enter your values. Bifrost stores the credential against your identity and the next tool call executes normally. See [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md) and [Per-User Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md).

> [!NOTE]
>
> If Claude Code behaves unexpectedly after any change to Bifrost's MCP auth settings, remove and re-add the server — Claude Code caches auth tokens per MCP server, and stale cached credentials can survive Reconnect.
