---
title: "Create and manage agent automations: Create an automation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/automations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create and manage agent automations: Create an automation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-3.md
---

# Create and manage agent automations

> Source: https://code.visualstudio.com/docs/agents/run/automations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create and manage agent automations: Create an automation.

## Create an automation

For guided setup, create an automation from chat with the built-in /automate skill. To enter the configuration yourself, follow the steps for local or cloud execution:

{% tabs id="automation-execution" %}
{% tab label="Local" %}

1. In the Agents window sidebar, select Automations.

1. Select the dropdown next to Create with Agent, and then select Create Manually. Alternatively, select one of the starter templates to prepopulate the prompt and schedule fields.

1. Leave Run in the Cloud off.

1. Enter a descriptive Name and a Prompt. Specify the task, its scope, and the output you expect. For example:

    ```prompt
    Summarize commits on the current branch from the last 24 hours.
    Group the summary by feature, fix, and maintenance work.
    Include commit references and flag changes that might need documentation.
    Do not modify files.
    ```

    If you start with a template, review and adapt its prompt before saving.

1. Choose the workspace where the agent should work, or Chat for a task that doesn't need project files. The available agents depend on this choice.

1. Choose an available agent and review other configuration options like the model and permissions. For a Git workspace, you can select New Worktree and a base branch when the agent supports isolation. Learn how to [choose an agent and code isolation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

1. Configure the Trigger to specify when the automation should run.

    You can choose between Manual or a recurring schedule.

1. Optionally, expand Advanced Settings to choose customizations or set an end date.

1. Review your automation settings, and then select Create.

Screenshot showing the automation creation form with the prompt, workspace, session configuration, and schedule controls.

## Create an automation (cont. 1)

> [!CAUTION]
> An automation can read files, run commands, and make changes according to its agent's permissions. Review the [permission level](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) before scheduling unattended work. Saving an automation doesn't bypass organization policies or guarantee that future runs won't need your approval.

{% /tab %}
{% tab label="Cloud" %}

feature(cloud-automations)

1. In the Agents window sidebar, select Automations.

1. Select the dropdown next to Create with Agent, and then select Create Manually. Alternatively, select one of the starter templates to prepopulate the prompt and schedule fields.

1. Turn on Run in the Cloud.

1. Choose an eligible private GitHub.com repository in the workspace picker. You can use a local clone or select a repository without cloning it to your machine. Public repositories aren't supported.

1. Enter a descriptive Name and Prompt. Make the task, scope, expected output, and safety constraints explicit. For example, name the automation 'Daily repository summary' and use:

    ```prompt
    Summarize commits merged into the default branch in the last 24 hours.
    Group them by feature, fix, and maintenance work.
    Include commit references and flag changes that might need documentation.
    Return the summary in the session. Do not modify files, open pull requests,
    or change issues.
    ```

1. Select an available model.

1. In Tools, select Configure allowed tools to choose which tools the automation can use. No tools are selected by default. Grant only the tools the task needs. For the summary example, allow repository-reading tools and leave tools that change files, issues, or pull requests off.

1. Choose an Owner.
