---
title: "Migrate customizations to the Copilot harness in VS Code: Open the migration list"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Open the migration list."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-3.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Open the migration list.

## Open the migration list

Before changing a customization:

* Commit or back up workspace files, scripts, and user settings that you might change.
* Choose a small task that works with the original customization. Record its expected result, required tools, and approvals so you can compare them after migration.
* Review the source and destination for each item. Original and migrated copies don't synchronize.
* If you don't maintain the repository, use Migrate with Agent to prepare a pull request, or ask a repository maintainer to make the change.

A notice appears in chat when a workspace requires customization migrations. Select Review Migrations to open the list. To open it directly:

1. In the Chat view or Agents window, select Copilot as the Session Target.
1. Run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)).
1. Select Migrations.

The migration tree groups the detected work by workspace and user scope.

Choose how to handle the migration:

* Migrate: select items in a group, review or change the destination when available, and select Migrate. VS Code performs the supported file move or conversion.
* Migrate with Agent: start a guided migration in chat for customizations that need semantic changes or repository work. This action uses Copilot credits. The agent creates a recovery bundle, preserves source files by default, and asks separately before it cleans up the source. For workspace migrations, it can prepare a pull request.
* Review: open an item under Needs manual review to understand why it cannot migrate automatically and edit its source configuration.

Use Ignore from a migration group's actions when you do not want to handle that group now. Select Show Ignored Migrations to restore ignored groups.

## Open the migration list (cont. 1)

Keep your backup until you verify the migration. Automatic MCP migration removes successfully migrated source entries, while Migrate with Agent preserves source files by default. Where an original remains, retire it only after verification and avoid leaving both copies active.

## Why migration is needed

The Copilot harness reads customizations from Copilot folders and portable formats. Move custom agents, instructions, and skills from editor-specific storage and configured custom locations to native harness folders so they can be discovered across Copilot clients. VS Code can forward files from configured locations for compatibility with existing editor workflows, but other clients do not inherit those settings.

> [!NOTE]
> For Local harness sessions feature(local-harness): The agent reads VS Code profile customizations and the additional locations configured through those settings. Moving a customization for the Copilot harness doesn't change which sources the Local harness reads.

Moving customizations to those locations has these benefits:

* The Copilot harness can load them directly without relying on an editor to provide them.
* Workspace customizations stay with the repository and can be shared through source control.
* VS Code and GitHub Copilot CLI read the same Copilot customization files. The GitHub Copilot app also uses repository and Copilot CLI skills and MCP server configuration.
* You can remove old location settings and avoid maintaining duplicate copies.

The destination depends on the migration type and scope. User-data migrations stay at user scope. Workspace migrations stay with the workspace. The migration tree shows the destination selected for each group.

For a complete list of customization types and supported locations, see the [Copilot customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet). Learn how these customizations appear in the [GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
