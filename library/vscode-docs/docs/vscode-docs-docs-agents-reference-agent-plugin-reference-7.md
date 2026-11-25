---
title: "Agent plugin authoring reference: Cross-tool compatibility"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugin authoring reference: Cross-tool compatibility."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-8.md
---

# Agent plugin authoring reference

> Source: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugin authoring reference: Cross-tool compatibility.

## Cross-tool compatibility

Agent Plugins 1.0 is an open standard designed for cross-tool compatibility. A conformant plugin uses a root plugin.json, puts skills in skills/, and puts MCP server configuration in mcp.json. Compatible clients can discover the portable component types they support from the same package.

Agent Plugins can also include client-specific manifest data and files under a stable reverse-domain namespace. Clients ignore namespaces they don't implement, so client-specific capabilities don't prevent other clients from loading the portable components. VS Code reads custom agents, slash commands, rules, hooks, and automation path configuration from the com.github.copilot namespace. Other clients only use the capabilities in that namespace that they support.

For example:

```text
my-plugin/
  plugin.json
  skills/
  mcp.json
  com.github.copilot/      # Read by VS Code and other Copilot clients
  com.example.client/      # Ignored by VS Code
```

VS Code continues to support existing Copilot, Claude, and legacy OpenPlugin formats. Plugins that don't declare the Agent Plugins schema continue to use their existing format-specific discovery rules.

For details about the portable format, see the [Agent Plugins specification](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md). For other formats, see the [GitHub Copilot CLI plugin reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference) and the [Claude Code plugin marketplace documentation](https://code.claude.com/docs/en/plugin-marketplaces).

## Marketplace source formats

Use setting(chat.plugins.marketplaces) (Experimental) to configure additional marketplace repositories in Settings. Supported source formats include:

* Shorthand: owner/repo for public GitHub repositories. For example, anthropics/claude-code. Append #<ref> to select a branch, tag, or full 40-character commit SHA.
* HTTPS git remote: a full URL ending in .git. For example, https://github.com/anthropics/claude-code.git.
* SCP-style git remote: SSH-style references. For example, git@github.com:anthropics/claude-code.git.
* File URI: a file:/// path to a marketplace repository already cloned on disk.

For example, add this property to settings.json, preserving other settings:

```json
{
    "chat.plugins.marketplaces": [
        "anthropics/claude-code"
    ]
}
```

For reproducible installations, use a full 40-character commit SHA, such as owner/repo#<commit-sha>. VS Code installs plugins from that exact revision. Branch and tag references use the revision they resolve to when the marketplace is fetched.

Private repositories are also supported. Sign in to GitHub and make sure you have read access to the marketplace repository. Organization membership alone doesn't grant repository access. If a public lookup fails, VS Code falls back to cloning the repository directly.

When a marketplace index declares a plugin at a relative path, VS Code verifies the repository, resolved revision, and path before installation. Sources with a missing revision, an invalid path, or an ambiguous path match are rejected.

Marketplace plugins can also reference external package sources such as npm or PyPI packages. For the full marketplace plugin schema, see the [Claude Code plugin marketplace documentation](https://code.claude.com/docs/en/plugin-marketplaces). Enterprise admins can [manage plugin and marketplace availability](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).
