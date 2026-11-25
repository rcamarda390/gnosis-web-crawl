---
title: "Create and manage agent automations: Create an automation from chat (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/automations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create and manage agent automations: Create an automation from chat (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-5.md
---

# Create and manage agent automations

> Source: https://code.visualstudio.com/docs/agents/run/automations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create and manage agent automations: Create an automation from chat (cont. 1).

## Create an automation from chat (cont. 1)

1. Open Automations to review the saved configuration, then run and review the automation before enabling recurring work.

For an explicit [one-time scheduling request](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md), you don't need a separate Create it message. Normal tool approvals still apply.

You can also ask the agent to change or remove an existing automation's end date. Review the resolved date and time zone before confirming the change. End dates stop future scheduled runs, not a run already in progress.

You can also ask for an automation in ordinary chat without invoking /automate. For a custom cadence, specify a cron expression and the time zone:

```prompt
Create a local Agent Host automation for this workspace.
Run at 9:00 AM and 5:00 PM Monday through Friday using the cron expression
0 9,17 * * MON-FRI in my local time zone.
Summarize commits from the last 24 hours. Do not modify files.
Save the automation disabled so I can review it before enabling scheduled runs.
```

Cron schedules require a local Agent Host and aren't supported for cloud automations. Review the cron schedule and syntax guidance before enabling the automation.

## Start from a template

Automation templates provide a starting name, prompt, and schedule that you can review and adapt:

* Built-in Templates contains templates included with VS Code.
* Templates from Plugins contains templates from enabled [Agent Plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). Each template shows a Plugin badge and its source plugin.

The template sections start expanded when you have no saved automations and collapsed when you have saved automations. A blue marker on Templates from Plugins indicates that an enabled plugin contributed a new template. Expand the section to clear the marker.

Select a template to open it in the New Automation dialog. Review the prompt and schedule, and then choose the workspace, agent, model, permissions, and isolation. The Enabled checkbox is cleared by default. Select it only after you review the complete configuration, and then select Create.

Disabling a plugin removes its templates from the view. Automations that you already created from those templates and their run history remain available.

## Run and review an automation

Select Run now on the automation card. The automation starts an agent session, and its run appears under History.

Select a run in History to open its session. Review the response and any changes before relying on the task's output. If the session needs approval, review the request there. If a run fails, inspect its error and session before trying again.

Each run uses the selected agent and model, so account for recurring usage when choosing a schedule.

For a cloud automation, the automation card and its history update while a run is active and show whether the run is queued, running, completed, or failed. Select a run to open its session in the Agents window, review its output, and send a follow-up when available. A follow-up continues that run's conversation. It doesn't update the automation's saved prompt or future triggers.

Select Refresh to retrieve changes made on GitHub. On a run, use Open on GitHub to review or manage it there, or if the session isn't available in the editor yet. If a run reports Needs input on GitHub, open it on GitHub to respond.
