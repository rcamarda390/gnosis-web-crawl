---
title: "Agent plugin authoring reference: How plugin MCP servers interact with other servers"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugin authoring reference: How plugin MCP servers interact with other servers."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-6.md
---

# Agent plugin authoring reference

> Source: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugin authoring reference: How plugin MCP servers interact with other servers.

## How plugin MCP servers interact with other servers

For Copilot sessions, open Chat: Open Customizations > MCP Servers in the intended session's context. Plugin MCP servers appear alongside native workspace and user servers. Use the server's available actions to control it or inspect output. If the plugin is disabled, Enable Plugin enables the plugin, not only that server.

Use [server and tool controls](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md) to distinguish stopping a running server, disabling it, and limiting available tools. Tool availability does not bypass host approvals or service authorization.

For the deprecated Local harness feature(local-harness), Configure Tools in the chat input selects tools for a request. MCP: List Servers provides controls for editor-managed server connections. These controls do not necessarily affect the runtime connection in a Copilot session.

Review the publisher, server commands, endpoints, and permissions before installing a plugin. Installation can make server code available to run; don't rely on a separate server trust prompt as the point at which to review it.

## Hooks in plugins

Plugins can include [hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) that run shell commands at specific points in the agent's workflow. Plugin-wide hooks work alongside your workspace and user-level hooks. When a plugin is enabled, these hooks fire in addition to any other hooks configured for the same event.

> [!NOTE]
> Hooks are client-specific and are not a portable Agent Plugins 1.0 component type. In an Agent Plugins package, they come from the com.github.copilot namespace.

Organizations can distribute approved hooks through plugins. When managed settings specify allowManagedHooksOnly: true, plugin hooks run only when the plugin is force-enabled by a managed enabledPlugins["plugin@marketplace"]: true entry. User enablement alone is not sufficient, and allowManagedHooksOnly does not itself enable the plugin. See [Deploy hooks through managed plugins](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

For Copilot sessions, use the [Copilot hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference) for configuration, event payloads, and output decisions. A plugin packages hooks; it does not translate Local harness scripts feature(local-harness) into the shared harness's contract.

When adopting or updating a plugin, follow [Migrate hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). Update the source package, not its installation cache. Check bundled scripts, path references, agent-scoped hooks, and any duplicate commands in user settings or repository hook files.

## Hook file location

The hook file location depends on the plugin format:

| Plugin format | Hook file path |
|---------------|----------------|
| Agent Plugins 1.0 | com.github.copilot/hooks/hooks.json |
| Claude | hooks/hooks.json |
| Copilot | hooks.json (at the plugin root) |

VS Code auto-detects the plugin format and discovers the hook file automatically.

```text
my-plugin/
  plugin.json
  com.github.copilot/
    hooks/
      hooks.json         # Hook configuration (Agent Plugins format)
  scripts/
    review-tool-copilot.cjs
```

## Hook configuration format

Use the hook schema supported by the plugin's target runtime. For Copilot, review the [command-hook format](https://docs.github.com/en/copilot/reference/hooks-reference#command-hooks) and [matcher semantics](https://docs.github.com/en/copilot/reference/hooks-reference#matcher-filtering). Event aliases can affect payload and tool names, so test scripts and matchers together.
