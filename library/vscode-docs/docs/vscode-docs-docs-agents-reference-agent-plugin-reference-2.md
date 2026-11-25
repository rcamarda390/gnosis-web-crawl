---
title: "Agent plugin authoring reference: Plugin manifest (plugin.json)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugin authoring reference: Plugin manifest (plugin.json)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-3.md
---

# Agent plugin authoring reference

> Source: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugin authoring reference: Plugin manifest (plugin.json).

## Plugin manifest (plugin.json)

An Agent Plugins 1.0 package has a plugin.json file at its root that declares the standard's schema:

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "my-dev-tools",
  "description": "React development utilities",
  "version": "1.2.0"
}
```

| Field | Type | Required | Description |
|-------|------|:--------:|-------------|
| $schema | string | Yes | Canonical Agent Plugins schema identifier. |
| name | string | Yes | Plugin name and package identifier. |
| version | string | No | Plugin version. Semantic Versioning is recommended. |
| description | string | No | Brief description of the plugin. |
| author | object | No | Author information with optional name, email, and url fields. |
| homepage | string | No | Documentation or homepage. |
| repository | string | No | Source repository. |
| license | string | No | License identifier. An SPDX identifier is recommended. |
| keywords | string[] | No | Search and discovery terms. |
| extensions | object | No | Client-specific data keyed by reverse-domain namespace. |

Skills are discovered from the skills/ folder, and MCP server configuration is discovered from the mcp.json file. You don't list these component paths in the manifest. Custom agents, hooks, commands, and MCP server definitions are not portable top-level manifest fields.

Copilot-specific components live in the com.github.copilot directory at the plugin root, and Copilot-specific manifest data goes under the matching key in extensions:

```text
my-plugin/
  plugin.json              # $schema declares Agent Plugins 1.0
  skills/                  # Portable: agent skills
  mcp.json                 # Portable: MCP server configuration
  com.github.copilot/      # Copilot-specific components
    agents/
    commands/
    rules/
    hooks/
      hooks.json
```

Other clients ignore the com.github.copilot namespace, so a package stays portable while keeping its Copilot capabilities.

## Plugin manifest (plugin.json) (cont. 1)

For the full field constraints and validation rules, see the [Agent Plugins manifest documentation](https://agent-plugins.org/plugin-authors/manifest).

> [!NOTE]
> Existing Copilot-format plugins that don't declare the Agent Plugins schema remain supported. For their manifest fields, see the [GitHub Copilot CLI plugin reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference#pluginjson).

## Plugin formats

VS Code auto-detects the plugin format by checking the root manifest and format-specific manifest paths. A root plugin.json that declares the canonical Agent Plugins $schema uses Agent Plugins semantics. The Copilot format is used as the default when no other format marker is found.

| Plugin format | Plugin manifest |
|---------------|-----------------|
| Agent Plugins 1.0 | plugin.json with $schema set to https://agent-plugins.org/schemas/1.0.0/plugin.schema.json |
| Copilot | plugin.json |
| Claude | .claude-plugin/plugin.json |
| Legacy OpenPlugin | .plugin/plugin.json |

### Plugin environment variables

Some plugin formats provide a root token that you can use in hook commands and MCP server configurations to reference files within the plugin directory. VS Code expands the token at runtime and also sets it as an environment variable in the hook or server process.

| Plugin format | Plugin root |
|---------------|------------------|
| Agent Plugins 1.0 | ${PLUGIN_ROOT} |
| Claude | ${CLAUDE_PLUGIN_ROOT} |
| Copilot | ${PLUGIN_ROOT} or ${CLAUDE_PLUGIN_ROOT} |
| Legacy OpenPlugin | ${PLUGIN_ROOT} |

Agent Plugins 1.0 also defines ${PLUGIN_ROOT} for packaged files and ${PLUGIN_DATA} for writable state that persists across plugin updates. VS Code preserves these placeholders for the plugin runtime to expand. For details about where placeholders are supported, see the [Agent Plugins specification](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md#9-environment-variables-and-placeholder-expansion).
