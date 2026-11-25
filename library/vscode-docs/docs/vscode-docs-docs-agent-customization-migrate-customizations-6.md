---
title: "Migrate customizations to the Copilot harness in VS Code: Convert prompt files to skills"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Convert prompt files to skills."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-7.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Convert prompt files to skills.

## Convert prompt files to skills

Copilot harness sessions use [agent skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) for reusable workflows and do not load *.prompt.md files. Convert workspace and user prompt files to skills to use those workflows with the Copilot harness. Prompt files remain supported in Local harness feature(local-harness) sessions.

> [!IMPORTANT]
> Conversion preserves explicit invocation by adding disable-model-invocation: true to the generated skill. If you later remove that restriction, the agent can select the skill automatically for relevant tasks. Review the description and instructions with the repository maintainer before enabling automatic invocation for a shared skill. Convert a personal workflow to a user skill instead.

To convert prompt files:

1. Expand Convert Prompt to Skills for the workspace or your profile.
1. Select the prompt files to convert.
1. Review the source and destination. Open a prompt if you want to inspect it.
1. Select Migrate.

Conversion maps the prompt file's name, description, and argument guidance to the skill. It does not preserve prompt-specific agent, model, or tools selection. VS Code lists omitted properties after migration. If the prompt depends on a specific agent, model, or tool set, use Migrate with Agent to create a corresponding custom agent or adapt the workflow.

In a new Copilot session, invoke the converted skill explicitly and compare its output and tool activity with the original prompt's result. Check any replacement agent or tool restrictions separately. Remove the old prompt file only after the workflow meets your requirements.

## Move user agents and instructions

The Copilot harness does not read custom agents and instructions stored in VS Code profile user data. User customization migration copies agents to ~/.copilot/agents and instructions to ~/.copilot/instructions without changing their names, types, or contents.

To move user customizations:

1. Expand User Data under Your profile.
1. Select the custom agents and instructions to move.
1. Review the user destination shown for the group.
1. Select Migrate.

The migrated files are not included in [Settings Sync](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md).

After migration, start a Copilot harness session and verify that the agents and instructions are available. See [custom agent locations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md) and [instruction file locations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md) for the supported destinations.
