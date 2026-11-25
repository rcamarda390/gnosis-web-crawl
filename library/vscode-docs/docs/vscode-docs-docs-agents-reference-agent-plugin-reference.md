---
title: "Agent plugin authoring reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugin authoring reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-2.md
---

# Agent plugin authoring reference

> Source: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugin authoring reference.

Package related customizations as a plugin that developers can install together. This reference covers manifests, directory layouts, component and marketplace configuration, management commands, and compatibility across plugin formats and agent harnesses.

Use it when creating a plugin or inspecting how its components are configured. To find, install, update, or remove an existing plugin, see [Use agent plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md).

## Package structure

Agent Plugins 1.0 defines skills and MCP servers as portable component types. Other capabilities are client-specific and use the standard's reverse-domain [client extension namespaces](https://agent-plugins.org/plugin-authors/client-extensions). VS Code reads Copilot-specific components from the com.github.copilot namespace and ignores namespaces owned by other clients.

| Capability | Description | Client-specific | Standard |
|------------|-------------|:--------------:|:--------:|
| [MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) | External tool integrations | | ✓ |
| [Skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) | Instructions, scripts, and resources that load on-demand | | ✓ |
| [Agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) | Specialized personas and tool configurations | ✓ | |
| [Hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) | Shell commands that run at specific points in the agent's workflow | ✓ | |
| Automation templates | Reusable prompts and schedules for agent tasks | ✓ | |
| Slash commands | Commands you can invoke with / in chat | ✓ | |

For example, a testing plugin might include a test-runner skill with scripts, a test-reviewer agent with read-only tools, and an MCP server for a test reporting dashboard. In the Agent Plugins format, the directory structure looks like this:

```text
my-testing-plugin/
  plugin.json              # Plugin metadata and configuration
  skills/
    test-runner/
      SKILL.md             # Testing skill instructions
      run-tests.sh         # Supporting script
  mcp.json                 # MCP server definitions
  automations/
    review.automation.md   # Automation template
  scripts/
    validate-tests.sh      # Hook script
  com.github.copilot/
    agents/
      test-reviewer.agent.md  # Code review agent
    hooks/
      hooks.json           # Hook configuration
```

## Package structure (cont. 1)

Plugins in the Copilot and Claude formats provide the same capabilities from different locations. See Plugin formats.
