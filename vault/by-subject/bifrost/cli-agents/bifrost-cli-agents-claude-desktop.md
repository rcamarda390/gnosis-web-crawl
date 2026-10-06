---
title: "Claude Desktop"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-desktop.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Claude Desktop."
relates_to: ["bifrost-cli-agents-claude-desktop-2"]
---

# Claude Desktop

> Source: https://docs.getbifrost.ai/cli-agents/claude-desktop.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Claude Desktop.

> Route Claude Desktop App traffic through Bifrost for multi-provider routing, virtual keys, and observability.

The [Claude Desktop App](https://claude.ai/download) brings Claude to your desktop with a chat interface and a built-in Code tab powered by [Claude Code](https://claude.com/product/claude-code). By routing the Code tab through Bifrost, you get multi-provider routing, virtual keys, budget controls, and full observability.

<Note>
  If your Allowed Headers are already set to `*`, you can skip this note. If not and you face issues integrating Bifrost with Claude Desktop, try switching to `*` or adding the specific headers required by your client. By default, Bifrost whitelists: `Content-Type`, `Authorization`, `X-Requested-With`, `X-Stainless-Timeout`, and `X-Api-Key`.
</Note>

## How It Works

The Claude Desktop App has two tabs with different routing behavior:

| Tab | Traffic | Bifrost Integration |
| - | - | - |
| **Code tab** | Uses the Anthropic Messages API (Claude Code under the hood) | Route inference through Bifrost's `/anthropic` endpoint |
| **Chat tab** | Connects directly to claude.ai | Connect to Bifrost's `/mcp` endpoint for MCP tools |

This guide covers configuring the **Code tab** for inference routing and the **Chat tab** for MCP tool access.

## Setup

### 1. Configure settings.json

Open `~/.claude/settings.json` and add the Bifrost endpoint and API key under the `env` key:

```json theme={null}
{
  "env": {
    "ANTHROPIC_API_KEY": "your-bifrost-virtual-key",
    "ANTHROPIC_BASE_URL": "http://localhost:8080/anthropic"
  }
}
```

For production deployments:

```json theme={null}
{
  "env": {
    "ANTHROPIC_API_KEY": "your-bifrost-virtual-key",
    "ANTHROPIC_BASE_URL": "https://bifrost.example.com/anthropic"
  }
}
```

<Tip>
  You can open this file by running `/config` inside Claude Code, or by editing `~/.claude/settings.json` directly. These settings are shared between the Desktop app and the CLI.
</Tip>

### 2. Start a New Session

Close any active session in the Code tab and start a new one for the settings to take effect.

## Native App Routing via the Gateway Provider (Developer Mode)

The steps above route the **Code tab** through Bifrost. The Claude Desktop app can also route its **native inference** through a custom gateway directly, without touching `~/.claude/settings.json`. This is configured in the app's **Developer** settings by setting the **inference provider** to **Gateway**.

<Note>
  The Developer settings and the Gateway inference provider are surfaced by Claude Desktop and may require Developer mode (or managed/enterprise enablement) to appear. If you don't see them, this flow isn't available in your build.
</Note>

## 1. Enable Developer Mode and Select Gateway

1. Open **Settings** and enable **Developer mode**.
2. Go to the **Developer** tab and find the **Inference provider** setting.
3. Set the inference provider to **Gateway**.

<Frame>
  <img src="https://mintcdn.com/bifrost/ozuV0cXqEIodfrWi/media/cli/claude-desktop-developer-gateway.png?fit=max&auto=format&n=ozuV0cXqEIodfrWi&q=85&s=9935dc90ab5d724c7c6ee90febdfc692" alt="Selecting Gateway as the inference provider in Claude Desktop Developer settings" width="1604" height="1104" data-path="media/cli/claude-desktop-developer-gateway.png" />
</Frame>
