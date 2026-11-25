---
title: "Quickstart: Complete your first task with an agent: 3. Review and validate the result"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/quickstart.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Quickstart: Complete your first task with an agent: 3. Review and validate the result."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart-4.md
---

# Quickstart: Complete your first task with an agent

> Source: https://code.visualstudio.com/docs/agents/quickstart.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quickstart: Complete your first task with an agent: 3. Review and validate the result.

## 3. Review and validate the result

It's important to review the generated code and outcome carefully. You can let the agent validate key scenarios and edge cases for you by running the app in the integrated browser and observing its behavior.

The agent might already have launched the integrated browser to validate that the app runs correctly as part of creating the task list web app in the previous steps.

In the following steps you'll ask the agent to validate the basic functionality of the task list web app.

{% tabs id="agent-surface" %}
{% tab label="Chat view" %}

1. The Chat view indicates it changed one file and shows diff stats. Select it to review the generated code and its diff.

1. Enter the following prompt to have the agent open the app in the integrated browser and validate its functionality.

    ```prompt
    Open index.html in the integrated browser and validate the app.
    Add a task, mark it complete, and delete it. Then add another task,
    reload the page, and verify that the task persists. If any step fails,
    fix the issue and repeat the complete flow.
    ```

1. Notice how the agent interacts with the integrated browser and autonomously validates different user scenarios.

Screenshot of the integrated browser validating the app.

{% /tab %}
{% tab label="Agents window" %}

1. Open the Changes panel in the right sidebar (kb(workbench.view.agentSessions.changesContainer)) and select index.html to review the generated code.

    If you're not happy with a specific part of the result, select it in the diff view and enter feedback to send it to the agent.

Screenshot of reviewing the generated code in the Changes panel.

1. Enter the following prompt to have the agent open the app in the integrated browser and validate its functionality.

## 3. Review and validate the result (cont. 1)

    ```prompt
    Open index.html in the integrated browser and validate the app.
    Add a task, mark it complete, and delete it. Then add another task,
    reload the page, and verify that the task persists. If any step fails,
    fix the issue and repeat the complete flow.
    ```

1. Notice how the agent interacts with the integrated browser and autonomously validates different user scenarios.

Screenshot of the integrated browser validating the app.

{% /tab %}
{% /tabs %}

For keyboard and screen reader access to the generated diffs, use the [Accessible Diff Viewer](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md).

## 4. Verify the result yourself

The agent's validation report helps you find problems, but it doesn't replace your own review. In the integrated browser:

1. Add a task and mark it complete.
1. Reload the page and confirm that the task and its completed state persist.
1. Delete the task and confirm that it doesn't return after another reload.

If a check fails, describe what you observed in chat and ask the agent to fix and retest it. Review the resulting diff before you commit the changes.

You have completed your first task with an agent. The agent interpreted your goal, created the code, exercised the app in the browser, and fixed issues it found. You reviewed both the code and the result.

## Stop, revise, or undo the work

If you're not satisfied with the agent's actions or the results, you have several options:

* Stop or redirect the current request: while a request is running, use the Send dropdown to choose Steer with Message or Stop and Send. Stopping doesn't undo actions that already completed.

* Revise the result: send a follow-up prompt. In a diff, you can select code and provide focused feedback when the interface offers that action.

* Undo file changes from a request: hover over an earlier request and select Restore Checkpoint. This restores affected workspace files and chat history. It doesn't reverse terminal commands, network requests, deployments, or changes to external services. Learn more about [reviewing and reverting agent changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).

If a follow-up doesn't resolve the problem, use [Get an agent back on track](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md) to choose your next recovery action.
