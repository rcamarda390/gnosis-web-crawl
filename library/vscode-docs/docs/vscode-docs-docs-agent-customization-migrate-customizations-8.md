---
title: "Migrate customizations to the Copilot harness in VS Code: Customizations without automatic migration"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Customizations without automatic migration."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-9.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Customizations without automatic migration.

## Customizations without automatic migration

The migration list does not automatically convert every customization type:

* Custom agents with Local harness-specific behavior: use Migrate with Agent when an agent depends on Local harness feature(local-harness) tool names, tool sets, hooks, or other behavior that needs semantic changes.
* Tool sets: deprecated and not supported in the Copilot harness. Replace tool-set references with tools configured for the workflow.
* Chat participants: deprecated and not supported in the Copilot harness. Replace participant capabilities with plugins that combine skills, MCP tools, and, when needed, MCP Apps.
* Hooks: there is no automatic hook conversion. Use Migrate with Agent for detected Local-format files. For other sources or manual migration, follow Migrate hooks to review discovery, command configuration, script inputs, and output decisions.
* Plugins and marketplaces: manage these separately from the migration list. See [Discover and install plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md).
* Extension-provided customizations: extensions can provide tools, MCP servers, custom agents, skills, and instructions. Keep the contributing extension installed. Extension tools are available only in editor chat while the extension runs. Learn how to [manage extension tools for the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

## Migrate hooks

Migrate a hook's configuration and its script. A file can load in the Copilot harness while its script no longer matches a tool, reads the wrong arguments, or returns an output the destination does not use. Copying a file or changing an event name alone does not verify a migration.

This procedure applies to personal hooks as well as shared hooks. VS Code, the GitHub Copilot app, and GitHub Copilot CLI use the same Copilot harness and hook format. The migration is from the older Local hook contract to that shared contract, not to a command-line tool.

The [Copilot hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference) documents the shared configuration and command-hook payloads. The [Local hooks reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference.md) describes the source format for an existing Local hook.

## Migrate Local-format hooks with the agent

The Agent Customizations editor marks detected Local-format hooks as Needs attention. This warning identifies a compatibility risk, not proof that the hook is broken.

1. Complete Prepare hooks for migration before starting.
1. In Hooks, open the affected hook and select Review Migrations. Alternatively, open the migration list directly.
1. Review the Local-Format Hooks group, which lists your detected workspace and user hook files.
1. Select Migrate with Agent in a local Copilot session. The agent reviews the hook file and its scripts together and asks before changing the intended behavior.
1. Review the resulting changes and verify the migration before relying on the hook.

Unlike a file move, hook migration can update the configuration and scripts in place. The recovery bundle includes the hook file and directly referenced scripts within the workspace or hook folder. Keep your own backup of other dependencies. For plugin or administrator-managed hooks, work with the publisher or administrator instead of changing an installed copy.

To migrate manually, use the preparation, source inventory, and conversion guidance below.
