---
title: "Agent plugin authoring reference: Test and distribute a plugin"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugin authoring reference: Test and distribute a plugin."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-8.md
---

# Agent plugin authoring reference

> Source: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugin authoring reference: Test and distribute a plugin.

## Test and distribute a plugin

Before distributing a plugin, verify its behavior with each harness and client you intend to support:

1. Register your development copy as a local plugin. This configuration is Experimental.
1. Check that its supported components appear, then run a representative task to verify the skills, agents, hooks, and tools that the plugin provides. Review any code that a hook or MCP server runs before testing.
1. If the plugin includes automation templates, confirm that they appear in Templates from Plugins and review their configuration before creating an automation.
1. Before publishing an update, bump the version field in plugin.json and in the marketplace.json plugin entry, if applicable. Follow the marketplace schema for your plugin format.
1. Test the [installation](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) and [update](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) paths that developers will use.

For marketplace schemas and distribution details, see the [Agent Plugins specification](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.0.0.md), the [GitHub Copilot CLI plugin reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference), and the [Claude Code marketplace documentation](https://code.claude.com/docs/en/plugin-marketplaces).

## Related resources

* [Create agent skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md)
* [Create custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md)
* [Configure agent hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md)
