---
title: "Create and manage agent automations: Create an automation (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/automations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create and manage agent automations: Create an automation (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-4.md
---

# Create and manage agent automations

> Source: https://code.visualstudio.com/docs/agents/run/automations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create and manage agent automations: Create an automation (cont. 2).

## Create an automation (cont. 2)

    * Only me: Only you can see and edit this automation definition, and its runs act as you.
    * Repository: The automation is owned by a private repository, and it runs as Copilot. Anyone with read access to the repository can see the automation definition. Anyone with write access to the repository can edit and run it.

    You can't change the owner after creation. The Automations view groups personal and repository-owned automations under Your automations and Shared automations.

1. Configure the Trigger to specify when the automation should run.

    You can choose between Manual, a recurring schedule, or responding to repository events (issues or pull requests).

1. Review your automation settings, and then select Create.

For the summary example, compare the cited commits with the repository history, confirm the summary covers the requested time window, and check that no files or issues changed. After this check, set a recurring schedule.

The cloud service runs the prompt in the selected repository. It doesn't use your local working tree, uncommitted changes, or local development environment.

{% /tab %}
{% /tabs %}

## Create an automation from chat

Use the built-in /automate skill in the Agents window to turn a completed task or a new idea into a recurring automation. The agent helps draft a reusable prompt and configuration for you to review before saving.

Start in any of these ways:

* Reuse a completed task: Enter /automate in the same chat. The agent uses the relevant goal, inputs, scope, and expected result, rather than saving the entire conversation. Add instructions after /automate to adjust what should repeat.
* Start from a new idea: In a new chat, enter /automate followed by the task you want to repeat. If you enter /automate without context, the agent suggests examples and helps you define a task.
* Start from the Automations view: Select Automations in the sidebar, and then select Create with Agent. This opens a new-session page with /automate prefilled. Add your task description and send the prompt.

For example, start a new chat with:

```prompt
/automate Create a local automation for this workspace that runs daily
at 9:00 AM in my local time zone.
Summarize commits from the last 24 hours, grouped by feature, fix, and maintenance.
Return the summary in the session. Do not modify files.
Stop scheduled runs two weeks from now.
Save the automation disabled so I can review it before enabling scheduled runs.
```

1. Answer questions about missing task or schedule details. The agent uses relevant information from the conversation instead of asking you to repeat it.

1. Review the proposed name, exact prompt, execution environment, workspace, schedule, time zone, and any end date. Check any proposed [permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) and constraints before proceeding.

1. Ask for changes, or say Create it to save the reviewed automation. Invoking /automate alone doesn't confirm creation. Normal tool approvals and organization policies still apply.
