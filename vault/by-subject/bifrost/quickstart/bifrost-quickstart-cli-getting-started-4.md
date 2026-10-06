---
title: "Bifrost CLI: MCP Integration"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/cli/getting-started.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Bifrost CLI: MCP Integration."
relates_to: ["bifrost-quickstart-cli-getting-started", "bifrost-quickstart-cli-getting-started-3"]
---

# Bifrost CLI

> Source: https://docs.getbifrost.ai/quickstart/cli/getting-started.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Bifrost CLI: MCP Integration.

## MCP Integration

When launching **Claude Code**, the CLI automatically registers Bifrost's MCP server endpoint (`/mcp`) so all your configured MCP tools are available inside the agent.

If a virtual key is configured, the CLI sets up authenticated MCP access with the correct `Authorization` header - no manual `claude mcp add-json` commands needed.

For other harnesses, the CLI prints the MCP server URL so you can configure it manually in your agent's settings.

## Troubleshooting

### "npm not found in path"

The CLI needs npm to install harnesses. Make sure Node.js is installed:

```bash theme={null}
node --version  # Should be 18+
npm --version
```

### Agent not found after install

If a harness was installed but the binary still isn't found, you may need to restart your terminal or add npm's global bin directory to your `PATH`:

```bash theme={null}
# Check npm global bin path
npm config get prefix

# Add to PATH (add to ~/.zshrc or ~/.bashrc for persistence)
export PATH="$(npm config get prefix)/bin:$PATH"
```

### Models not loading

If the model list doesn't load, check that:

1. Your Bifrost gateway is running and accessible at the configured base URL
2. You have at least one provider configured in Bifrost
3. If using virtual keys, your key has permission to list models

### Virtual key not persisting

The CLI stores virtual keys in your OS keyring. On Linux, ensure `gnome-keyring` or `kwallet` is running. If keyring access fails, the CLI will log a warning but continue working - the key will need to be re-entered next session.

## Next Steps

<CardGroup cols={2}>
  <Card title="Gateway Setup" icon="server" href="/quickstart/gateway/setting-up">
    Set up a Bifrost gateway if you haven't already
  </Card>

  <Card title="Provider Configuration" icon="gear" href="/quickstart/gateway/provider-configuration">
    Configure AI providers in your Bifrost gateway
  </Card>

  <Card title="Virtual Keys" icon="key" href="/features/governance/virtual-keys">
    Set up authentication and usage limits
  </Card>

  <Card title="MCP Gateway" icon="toolbox" href="/mcp/overview">
    Configure MCP tools for your agents
  </Card>
</CardGroup>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
