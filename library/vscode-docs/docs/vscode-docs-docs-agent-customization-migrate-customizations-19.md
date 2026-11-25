---
title: "Migrate customizations to the Copilot harness in VS Code: Do I need to move every custom agent into the repository agent"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Do I need to move every custom agent into the repository agent."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-18.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Do I need to move every custom agent into the repository agent.

## Do I need to move every custom agent into the repository agents folder?

Use a native Copilot location, but it does not have to be a repository folder. Store shared agents in .github/agents and personal agents in ~/.copilot/agents. These are the recommended locations for using agents across Copilot clients.

The setting(chat.agentFilesLocations) setting is not deprecated, and the editor forwards agents from additional configured locations to the Copilot harness. This is compatibility support, not the recommended setup: GitHub Copilot CLI and the GitHub Copilot app do not read this editor setting. See configured-location migration.

For dynamically downloaded agents, configure the tool that generates them to use a native workspace or user agent folder. Verify that the generated files are valid agent files and appear in Chat: Open Customizations for the selected harness. If they remain missing, include the product version, local or remote environment, path, and a minimal agent definition in a bug report. Remove secrets from the report.

## Why does my coordinator's subagent invocation stop working?

Local invokes subagents with runSubagent. The Copilot harness uses its native task tool. An instruction that requires a specific Local tool name does not switch to the Copilot tool automatically.

Review both the coordinator's Markdown instructions and its tools list. Prefer instructions such as 'delegate this review to the reviewer agent' when the workflow should work across harnesses. If the workflow requires an explicit tool call, adapt its name and arguments to the selected harness instead of only renaming the tool. Verify that each specialist is discovered and available for subagent invocation. See [Subagents by harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md).

## Why does an agent fail with a tool-discovery capability error?

Finding an agent file does not mean that its tool list is compatible with the selected harness. Local delegation references such as agent/runSubagent and user-defined tool sets aren't portable Copilot tool configurations. Qualified client-tool references, including vscode/<tool>, can be valid when those tools are provided to the Copilot session.

Review each entry in tools against the capabilities available in the Copilot session. Select Copilot before [editing the agent file](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md) and use its completions to preserve canonical tool references. Check the [Tools tab](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md), the [custom agent tool reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md), and tool-set migration guidance. Keep required capabilities explicitly configured. Removing the entire tool restriction is not an equivalent migration.

Do not assume that removing a prefix or replacing a tool name fixes every discovery error. These editor hints aren't proof of a runtime tool-discovery failure.

A separate report, [microsoft/vscode#342961](https://github.com/microsoft/vscode/issues/342961), describes tool search returning no results even when MCP tools are callable. If compatible tools still cannot be discovered, report the exact error, selected model, agent tool list, and environment rather than treating every discovery failure as an authentication problem.

## Related resources

* [Create and manage agent customizations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md)
* [Choose and configure an agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md)
* [Agent customization concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md)
