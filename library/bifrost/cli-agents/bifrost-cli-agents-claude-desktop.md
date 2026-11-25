---
title: "Claude Desktop"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-desktop.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Desktop."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop-2.md
---

# Claude Desktop

> Source: https://docs.getbifrost.ai/cli-agents/claude-desktop.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Desktop.

> Route Claude Desktop App traffic through Bifrost for multi-provider routing, virtual keys, and observability.

The [Claude Desktop App](https://claude.ai/download) brings Claude to your desktop with a chat interface and a built-in Code tab powered by [Claude Code](https://claude.com/product/claude-code). By routing the Code tab through Bifrost, you get multi-provider routing, virtual keys, budget controls, and full observability.

> [!NOTE]
>
> If your Allowed Headers are already set to *, you can skip this note. If not and you face issues integrating Bifrost with Claude Desktop, try switching to * or adding the specific headers required by your client. By default, Bifrost whitelists: Content-Type, Authorization, X-Requested-With, X-Stainless-Timeout, and X-Api-Key.

## How It Works

Routing depends on how Desktop is deployed:

| Surface | Bifrost integration |
| - | - |
| Claude Desktop on 3P (Chat, Cowork, and Code inference) | Configure the Gateway provider and inferenceCustomHeaders in Desktop's third-party inference configuration |
| Local Claude Code running outside Desktop's host-managed provider configuration | Configure Claude Code settings or launch through Bifrost CLI |
| Standard claude.ai Chat without third-party inference | Bifrost MCP integration covers tool calls, not the chat model's inference |

Claude Code settings are not a substitute for Desktop on 3P configuration. The following project instructions target Desktop on 3P. The later settings-file setup is for local Code configurations that honor those settings.

## Attribute inference to a Bifrost project

Claude Desktop on 3P supports project headers, independently of Claude Code's ~/.claude/settings.json. In Developer → Configure Third-Party Inference, configure your gateway and existing credential, then set Custom inference headers (inferenceCustomHeaders, available since Desktop 1.8089.0):

```json theme={null}
{
  "inferenceProvider": "gateway",
  "inferenceGatewayBaseUrl": "https://bifrost.example.com/anthropic",
  "inferenceCustomHeaders": {
    "x-bf-project-id": "PROJECT_ID"
  }
}
```

This is a fragment of Desktop's third-party inference configuration, not claude_desktop_config.json or Claude Code settings. Keep your existing authentication fields. If Bifrost is mounted under a URL prefix, include it before /anthropic, for example https://bifrost.example.com/bifrost/anthropic. x-bf-project-name can replace the ID header. Send only one selector, and do not put credentials in inferenceCustomHeaders.

The setting tags model requests through the configured Desktop inference connection; it is not a per-chat or per-Claude-Project mapping. Do not assume that changing a Claude Project in the UI changes the Bifrost project. For concurrent independently attributed work, use separate CLI sessions with --project-id or --project-name.
