---
title: "Migrate customizations to the Copilot harness in VS Code: Move customizations from configured locations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Move customizations from configured locations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-8.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Move customizations from configured locations.

## Move customizations from configured locations

Use native Copilot folders rather than adding custom search locations. Native locations let the harness discover customizations without relying on the editor. GitHub Copilot CLI and the GitHub Copilot app do not inherit VS Code location settings.

The following settings remain supported for compatibility with existing editor workflows and are not deprecated:

* setting(chat.agentFilesLocations)
* setting(chat.instructionsFilesLocations)

The setting(chat.agentSkillsLocations) setting is deprecated. Move skills to native harness folders rather than adding new skill search locations. The older chat.modeFilesLocations setting is also deprecated.

VS Code forwards files discovered in additional configured locations to Agent Host harnesses, including Copilot. The harness does not read the settings itself. Additional locations supplement the harness's built-in locations without removing them.

Although these settings remain supported, custom locations are not recommended for Copilot workflows because they are editor-specific. If an MCP tool downloads specialist agents, update it to write to a native workspace or user agent folder rather than adding another search location.

Move existing files to the native Copilot folders for their scope:

| Customization | Workspace destination | User destination |
|---------------|-----------------------|------------------|
| Custom agents | .github/agents | ~/.copilot/agents |
| Instructions | .github/instructions | ~/.copilot/instructions |
| Skills | .github/skills or .agents/skills | ~/.copilot/skills or ~/.agents/skills |

To migrate custom locations:

1. Expand Custom location settings for the workspace or your profile.
1. Select the agents, instructions, and skills to move.
1. Review or change the destination for the group.
1. Select Migrate.

Prompt files from setting(chat.promptFilesLocations) are handled by prompt file migration, not location migration.

## Move customizations from configured locations (cont. 1)

Standalone GitHub Copilot CLI does not inherit these editor settings. It separately supports additional instruction directories through COPILOT_CUSTOM_INSTRUCTIONS_DIRS. VS Code does not migrate or clear that environment variable.

> [!NOTE]
> The migration list can suggest moving files from configured locations even when they work through editor forwarding. Review the destinations and avoid leaving duplicate active copies after migration. The migration suggestion behavior is tracked in [microsoft/vscode#342185](https://github.com/microsoft/vscode/issues/342185).

## Verify the migration

After completing the migration path for your customization:

1. Start a new Copilot harness session in the repository and environment where you intend to use it.
1. Confirm that the migrated agents, instructions, skills, MCP servers, or plugins appear in the Agent Customizations editor. This checks discovery, not whether they work.
1. Repeat the representative task you chose before migration without restating the customization's guidance.
1. Check actual inclusion or invocation through references, tool activity, or hook execution logs, as applicable. Compare the output, tools, and approvals with your expected result.
1. For a replaced tool set, check for missing capabilities and preserved tool restrictions. For a replaced participant, test its workflows, unavailable-service errors, approvals, input collection, and any MCP App interactions.
1. Check that old and migrated copies aren't both active.
1. Review and commit workspace migrations when your team should share them. Remove remaining old files and settings only after the migrated customization works.

For remote or Dev Container sessions, perform these checks in the destination environment. User customization folders belong to the machine or container where the agent runs. Hook migrations also require the script and live-session checks below.
