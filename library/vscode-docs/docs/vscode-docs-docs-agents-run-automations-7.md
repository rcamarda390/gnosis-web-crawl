---
title: "Create and manage agent automations: Share an automation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/automations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create and manage agent automations: Share an automation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-8.md
---

# Create and manage agent automations

> Source: https://code.visualstudio.com/docs/agents/run/automations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create and manage agent automations: Share an automation.

## Share an automation

Export a local automation as a .automation.md file to reuse it on another machine or share it with someone else. The file is readable Markdown with YAML frontmatter and contains only portable information:

* Name and prompt.
* Manual, hourly, daily, weekly, or cron schedule.
* An optional end date.
* File format version and portable identifier.

Exported cron schedules use timeZone: local, so the importing machine uses its own local time zone. A cron schedule whose configured time zone differs from your current local time zone can't be exported.

Files with an end date use [format version 2](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md) and preserve the fixed cutoff, not a duration that restarts on import. Review or change the end date before enabling an imported automation.

The file doesn't include the workspace, provider, model, permissions, enabled state, or run history. The person who imports the file chooses these options locally.

Cloud automations don't offer Export. Manage their definitions and triggers on GitHub rather than relying on an exported .automation.md file to reproduce them.

## Export an automation

1. On the automation card, select More Actions > Export.

1. Choose where to save the proposed .automation.md file.

You can open the exported file in an editor to review its prompt and schedule before you share it.

## Import an automation

1. Select Import Automation in the Automations view, and then choose a .automation.md file. You can also drag one .automation.md file anywhere over the view.

1. In the New Automation dialog, review the imported name, prompt, schedule, and any end date.

1. Choose the workspace, agent, model, permissions, and isolation for the automation.

1. The Enabled checkbox is cleared by default. Select it only after you review the complete configuration, and then select Create.

VS Code rejects unsupported files instead of silently changing their schedule or importing execution permissions.

## Manage an automation

* Edit: select the automation's name, update its supported fields, and select Save. For time-limited work, set or change an end date. A cloud automation's repository and Owner can't change after creation. Create another automation to use a different repository or owner, and disable the original if it should no longer run.
* Enable or disable future runs: select More Actions > Enable or Disable. Disabling an automation doesn't stop a run already in progress.
* Duplicate: select More Actions > Duplicate, review the copy in the New Automation dialog, and select Create. Duplicate event-triggered cloud automations on GitHub to preserve their complete configuration.
* Stop an active run: select Stop for the run in History when available. This requests cancellation, not a rollback of completed actions.
* Export (local only): select More Actions > Export. For more information, see Share an automation.
* Open on GitHub (cloud only): select More Actions > Open on GitHub to open the automation definition. Use this action on an individual run to open that run instead.
* Delete: select More Actions > Delete and confirm. This permanently deletes the automation and its run history.

For cloud automations, edit, enable, disable, and delete actions update the automation on GitHub. Disabling a cloud automation prevents future scheduled runs but doesn't stop a run in progress. Deleting it removes the cloud automation and its schedule from GitHub. Select Refresh after managing an automation on GitHub to update the Automations view.

> [!IMPORTANT]
> Turning off setting(chat.automations.cloud.enabled) or setting(chat.automations.enabled) hides cloud automation controls in VS Code, but it doesn't stop schedules or event triggers that are already active on GitHub. Disable or delete those cloud automations before turning off the settings.
