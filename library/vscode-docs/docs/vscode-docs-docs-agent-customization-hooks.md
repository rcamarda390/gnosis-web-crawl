---
title: "Configure agent hooks in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure agent hooks in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks-2.md
---

# Configure agent hooks in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agent-customization/hooks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure agent hooks in Visual Studio Code.

Hooks run custom actions at specific points in the agent's workflow, such as before or after a tool runs. Use them to add context, validate a tool call, run a formatter, or record an event without relying on the model to request the action.

Use the Agent Customizations editor to create and manage hooks for the shared Copilot runtime. This article walks through creating a hook, adding its supporting script, and verifying the result. If you already have hooks for another harness, start with [Migrate hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). Migration includes user folders, settings, custom agents, and plugins, not only repository files.

> [!NOTE]
> Individual provider implementations can have a different lifecycle status and release schedule.

> [!IMPORTANT]
> Your organization might restrict which hooks can run. Claude and Codex harnesses are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits them. Contact the IT team that deployed the settings to discuss access. Administrators can learn how to [manage hooks in enterprise environments](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

## Choose the hook implementation for your session

Select Copilot from the Session Target UI control to use the Copilot harness. VS Code, the GitHub Copilot app, and GitHub Copilot CLI share this harness and its hook format. You do not need to install or use the CLI to configure hooks in the editor.

Use the [Copilot hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference) for command configuration, event inputs, and outputs.

Other session targets use their own hook implementations:

| Session Target choice | Configuration and event reference |
|--------------------------|-----------------------------------|
| Claude | [Claude hooks reference](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) |
| Codex | [Codex hooks documentation](https://developers.openai.com/codex/hooks/) |

[Cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions) use the Copilot harness in a managed environment. Local hook files aren't automatically copied to that environment. Check the configuration available in the cloud workspace rather than assuming that hooks on your machine apply there.

The Local harness feature(local-harness) has a separate [Local hooks reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference.md). Use it to interpret existing hooks during migration, not as the schema for a new Copilot hook.

## Migrate hooks between harnesses

Sharing a hook file location does not establish runtime compatibility. Event naming can select a different payload, tool names and arguments can change, and output or error behavior can differ.

Follow the [hook migration procedure and compatibility matrix](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) before reusing a hook. Select the destination harness and start a test session; changing only the language model does not test migration.

For hook files marked as using the deprecated Local format, start with [Migrate with Agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). The migration reviews the configuration and its supporting scripts together.
