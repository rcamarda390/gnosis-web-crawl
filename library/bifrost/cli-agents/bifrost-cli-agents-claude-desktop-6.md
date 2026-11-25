---
title: "Claude Desktop: Behind a VPN or Private Network (MCPB) (cont. 2)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-desktop.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Desktop: Behind a VPN or Private Network (MCPB) (cont. 2)."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop-5.md
---

# Claude Desktop

> Source: https://docs.getbifrost.ai/cli-agents/claude-desktop.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Desktop: Behind a VPN or Private Network (MCPB) (cont. 2).

## Behind a VPN or Private Network (MCPB) (cont. 2)

4. Install it in Claude Desktop by double-clicking the .mcpb file (or via Settings → Extensions → Advanced settings → Install Extension…). Confirm the server_url, then grant permissions. On first use it opens your browser to complete OAuth login against Bifrost; tokens are cached locally under ~/.mcp-auth.

> [!NOTE]
>
> To skip the OAuth browser flow entirely and authenticate with a Bifrost virtual key instead, pass it as a static header using mcp-remote's --header flag. Add a virtual_key field to user_config and reference it from mcp_config.args:
>
> ```json theme={null}
> "user_config": {
>   "server_url": { "...": "..." },
>   "virtual_key": {
>     "type": "string",
>     "title": "Bifrost Virtual Key",
>     "description": "Bifrost virtual key sent as a Bearer token.",
>     "sensitive": true,
>     "required": true
>   }
> }
> ```
>
> ```json theme={null}
> "args": [
>   "${__dirname}/node_modules/mcp-remote/dist/proxy.js",
>   "${user_config.server_url}",
>   "3335",
>   "--header",
>   "Authorization:Bearer ${user_config.virtual_key}"
> ]
> ```
>
> Marking the field sensitive: true masks it in the Claude Desktop extension settings UI. With a valid Authorization header present, mcp-remote connects directly and never opens a browser for OAuth.

## Enterprise Deployment

For organization-wide Bifrost routing, deploy a managed-settings.json file via MDM (Jamf, Kandji, Intune):

* macOS: /Library/Application Support/ClaudeCode/managed-settings.json
* Windows: C:\Program Files\ClaudeCode\managed-settings.json

```json theme={null}
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://bifrost.example.com/anthropic",
    "ANTHROPIC_API_KEY": "org-bifrost-virtual-key"
  }
}
```

Managed settings cannot be overridden by individual users, ensuring all Code tab traffic routes through Bifrost.

## Observability

All Claude Desktop Code tab requests through Bifrost are logged. Monitor them at http://localhost:8080/logs - filter by provider, model, or search through conversation content to track usage patterns across your organization.

## Next Steps

* [Provider Configuration](https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md) - Configure AI providers in Bifrost
* [Virtual Keys](https://docs.getbifrost.ai/features/governance/virtual-keys.md) - Set up usage limits and access control
* [Built-in Observability](by-subject/bifrost/features/bifrost-features-observability-default.md) - Monitor all AI traffic
* [MCP Gateway](https://docs.getbifrost.ai/mcp/overview.md#bifrost-as-an-mcp-gateway) - Full MCP server setup and tool filtering
