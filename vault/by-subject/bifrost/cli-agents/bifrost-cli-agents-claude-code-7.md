---
title: "Claude Code: FAQs (cont. 2)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Claude Code: FAQs (cont. 2)."
relates_to: ["bifrost-cli-agents-claude-code", "bifrost-cli-agents-claude-code-6"]
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Claude Code: FAQs (cont. 2).

## FAQs (cont. 2)

  <Accordion title="A per-user MCP returns an `mcp_auth_required` URL on first call">
    Expected behavior for `per_user_oauth` and `per_user_headers` MCPs. Open the URL surfaced in the tool result — for OAuth flows it points at the upstream provider's consent page; for headers flows it points at a Bifrost form to enter your values. Bifrost stores the credential against your identity and the next tool call executes normally. See [Per-User OAuth](/mcp/auth/per-user-oauth) and [Per-User Headers](/mcp/auth/per-user-headers).
  </Accordion>
</AccordionGroup>

<Note>
  If Claude Code behaves unexpectedly after any change to Bifrost's MCP auth settings, remove and re-add the server — Claude Code caches auth tokens per MCP server, and stale cached credentials can survive Reconnect.
</Note>

## Checklist

1. Ensure the model selected is same as you configured in the `settings.json`.
   <Frame>
     <img src="https://mintcdn.com/bifrost/LUwbqo235gExQvy8/media/cli/claude-cli-model-selection.png?fit=max&auto=format&n=LUwbqo235gExQvy8&q=85&s=8167f5000f9d94c7ddfdd605cea26108" alt="Selected model in Claude cli" width="3508" height="2232" data-path="media/cli/claude-cli-model-selection.png" />
   </Frame>
   If this is not the case -
2. Select model using /config
3. Execute `/config`
4. Search for model
5. Select the correct model
   <Frame>
     <img src="https://mintcdn.com/bifrost/LUwbqo235gExQvy8/media/cli/claude-code-config-model-selection.png?fit=max&auto=format&n=LUwbqo235gExQvy8&q=85&s=9e99d5c63fb40b0c9e2733fac730c3e1" alt="Claude code model selection using /config" width="3498" height="2234" data-path="media/cli/claude-code-config-model-selection.png" />
   </Frame>
6. Or pass the model using `/model <model_name>` e.g., `/model sonnet-model`

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
