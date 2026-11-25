---
title: "Agent plugin authoring reference: Automation template format (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugin authoring reference: Automation template format (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-5.md
---

# Agent plugin authoring reference

> Source: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugin authoring reference: Automation template format (cont. 1).

## Automation template format (cont. 1)

| Schedule | YAML |
|----------|------|
| Manual | kind: manual |
| Hourly | kind: hourly |
| Daily | kind: cron, a five-field expression such as "0 9 * * *", and timeZone: local |
| Weekly | kind: cron, a five-field expression such as "30 10 * * 5", and timeZone: local |
| Cron | kind: cron, a supported five-field expression such as "0 9,17 * * MON-FRI", and timeZone: local |

Cron schedules support the [five-field expression syntax](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md), including lists, ranges, and steps. Cron templates require timeZone: local. Named time zones aren't supported in template files. VS Code ignores invalid templates rather than changing their schedule.

Plugin templates can't specify a workspace, provider, model, permissions, enabled state, or run history. When someone selects a template, the New Automation dialog opens so they can review the prompt and choose the execution configuration. The Enabled checkbox is cleared by default.

Disabling a plugin removes its templates from the Automations view. Automations that were previously created from those templates and their run history remain available.

## MCP servers in plugins

Plugins can bundle [MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) to provide agents with additional tools and data sources. In Copilot sessions, these servers are delivered with the plugin rather than forwarded as separate editor-managed definitions. Don't copy them into your personal configuration unless you intend to maintain an independent server entry.

Enabling a plugin makes its MCP servers available to the runtime, subject to server enablement, authentication, and policy. Disabling the plugin makes its servers unavailable. Server startup and available capabilities depend on the harness and client; see [MCP support and limitations](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md).

## MCP configuration file

{% tabs id="mcp-configuration" %}
{% tab label="Agent Plugins 1.0" %}

Place MCP server definitions in the mcp.json file at the plugin root and follow the [portable MCP configuration format](https://agent-plugins.org/plugin-authors/mcp-servers).

```text
my-plugin/
  plugin.json             # Plugin metadata and configuration
  skills/
  mcp.json              # MCP server definitions
  servers/
    db-server             # Server executable
  config.json             # Server configuration
```

{% /tab %}

{% tab label="Copilot and Claude" %}

Place MCP server definitions in the .mcp.json file at the plugin root. VS Code discovers this file automatically when it loads the plugin.

```text
my-plugin/
  plugin.json             # Plugin metadata and configuration
  skills/
  .mcp.json              # MCP server definitions
  servers/
    db-server             # Server executable
  config.json             # Server configuration
```

In the .mcp.json file, MCP servers are defined in a top-level mcpServers object. Each server entry specifies a command, arguments, and optional environment variables:

```json
{
  "mcpServers": {
    "plugin-database": {
      "command": "${CLAUDE_PLUGIN_ROOT}/servers/db-server",
      "args": ["--config", "${CLAUDE_PLUGIN_ROOT}/config.json"],
      "env": {
        "DB_PATH": "${CLAUDE_PLUGIN_ROOT}/data"
      }
    },
    "plugin-api": {
      "command": "npx",
      "args": ["@company/mcp-server", "--plugin-mode"],
      "cwd": "${CLAUDE_PLUGIN_ROOT}"
    }
  }
}
```

## Reference plugin paths in server configuration

For Claude-format plugins, use the ${CLAUDE_PLUGIN_ROOT} token in MCP server fields to reference executables and files within the plugin directory. VS Code expands this token in the following fields:

* command: the executable path
* args: command-line arguments
* cwd: working directory
* env: environment variable values
* envFile: path to an environment file
* url: for HTTP-based MCP servers
* headers: HTTP header values

VS Code also injects a CLAUDE_PLUGIN_ROOT environment variable into the server process, so server code can access the plugin path at runtime.

{% /tab %}

{% /tabs %}
