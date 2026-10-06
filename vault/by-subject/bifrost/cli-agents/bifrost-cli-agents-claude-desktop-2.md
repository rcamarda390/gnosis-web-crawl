---
title: "Claude Desktop: 2a. Authenticate with a Virtual Key (Direct)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-desktop.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Claude Desktop: 2a. Authenticate with a Virtual Key (Direct)."
relates_to: ["bifrost-cli-agents-claude-desktop", "bifrost-cli-agents-claude-desktop-3"]
---

# Claude Desktop

> Source: https://docs.getbifrost.ai/cli-agents/claude-desktop.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Claude Desktop: 2a. Authenticate with a Virtual Key (Direct).

## 2a. Authenticate with a Virtual Key (Direct)

Fill in the gateway fields to point Claude Desktop at Bifrost:

| Field | Value |
| - | - |
| **Gateway base URL** | `https://<your-bifrost-host>/anthropic` |
| **Auth scheme** | `x-api-key` or `bearer` (both work) |
| **Gateway API key** | Your Bifrost virtual key |

A few things to get right:

* **Use the `/anthropic` path.** Claude Desktop appends `/v1/messages` to the base URL, and Bifrost serves the Anthropic Messages API under `/anthropic` (so requests land on `/anthropic/v1/messages`).

* **The virtual key is the credential.** With either auth scheme, set the key to your Bifrost virtual key — Bifrost recognizes a virtual key sent as `Authorization: Bearer <vk>` or `X-Api-Key: <vk>`.

<Frame>
  <img src="https://mintcdn.com/bifrost/ozuV0cXqEIodfrWi/media/cli/claude-desktop-gateway-config-vk.png?fit=max&auto=format&n=ozuV0cXqEIodfrWi&q=85&s=94cddfb3e5d7b0d0d41df82b421364a7" alt="Configuring the gateway base URL, auth scheme, and API key in Claude Desktop" width="1720" height="1152" data-path="media/cli/claude-desktop-gateway-config-vk.png" />
</Frame>

After saving, **restart Claude Desktop** so it picks up the gateway configuration.

## 2b. Authenticate with SSO

Instead of a static virtual key, you can set the gateway auth scheme to **Interactive sign-in** and have Claude Desktop authenticate against your identity provider. The **Gateway base URL** is the same as in 2a (`https://<your-bifrost-host>/anthropic`, including the `/anthropic` suffix) — only the auth scheme changes.

<Frame>
  <img src="https://mintcdn.com/bifrost/ozuV0cXqEIodfrWi/media/cli/claude-desktop-gateway-config-idp.png?fit=max&auto=format&n=ozuV0cXqEIodfrWi&q=85&s=9deaecf37481bb023dc4b0a9b97e3546" alt="Configuring the gateway base URL, auth scheme, and API key in Claude Desktop through IdP" width="2094" height="1844" data-path="media/cli/claude-desktop-gateway-config-idp.png" />
</Frame>

This will allow users to log in directly onto their Bifrost through the configured IdP.

## Why You Only See Anthropic Models

When you list models through the gateway, you'll notice that only Claude-family models show up in Claude Desktop — even though Bifrost is configured with models from many providers.

This is expected. **Claude Desktop deliberately displays only its own Claude-family models**, and quietly hides everything else returned by the gateway. It is a client-side decision made by the Claude Desktop app — it is **not** a limitation or misconfiguration on the Bifrost side. Bifrost returns every model you've allowed (you can confirm this by calling its list-models endpoint directly); the app simply chooses not to show the non-Claude ones in its picker.

If you need to use non-Claude models from Bifrost in Claude tooling, route through the **Code tab** instead (configured in the [Setup](#setup) section above), where model tiers can be pinned or aliased to any provider.

## MCP Integration (Chat Tab)

The Chat tab supports MCP servers configured in `claude_desktop_config.json`. Connect to Bifrost's MCP endpoint to give the Chat tab access to all your aggregated MCP tools:

**Config file locations:**

* **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
* **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json theme={null}
{
  "mcpServers": {
    "bifrost": {
      "url": "http://localhost:8080/mcp",
      "headers": {
        "Authorization": "Bearer your-bifrost-virtual-key"
      }
    }
  }
}
```

<Note>
  MCP servers in `claude_desktop_config.json` are for the **Chat tab only**. For MCP in the Code tab, configure servers in `~/.claude.json` or your project's `.mcp.json` file. See [MCP Gateway](/mcp/overview#bifrost-as-an-mcp-gateway) for full setup details.
</Note>
