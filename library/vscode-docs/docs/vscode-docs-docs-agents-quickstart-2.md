---
title: "Quickstart: Complete your first task with an agent: 2. Build the app (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/quickstart.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Quickstart: Complete your first task with an agent: 2. Build the app (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart-3.md
---

# Quickstart: Complete your first task with an agent

> Source: https://code.visualstudio.com/docs/agents/quickstart.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quickstart: Complete your first task with an agent: 2. Build the app (cont. 1).

## 2. Build the app (cont. 1)

    The agent creates the index.html file and saves updates as it progresses. Approval prompts appear for actions that aren't covered by your approval settings.

    > [!TIP]
    > At any time you can stop the agent by selecting the Stop button in the chat input or steer it in another direction by sending a new prompt.

1. If the agent asks to open the index.html file in the integrated browser, select Allow in this Session. You can interact with the app directly in the integrated browser in VS Code.

Screenshot of interacting with the app in the integrated browser.

{% /tab %}
{% tab label="Agents window" %}

The Agents window is a dedicated window for interacting with agents across different projects.

1. To open the Agents window, select Open in Agents in the title bar of VS Code or run Chat: Open Agents window from the Command Palette (kb(workbench.action.showCommands)).

Screenshot of opening the Agents window in VS Code.

1. Select New at the top of the left sidebar to start a new agent session.

Screenshot of starting a new agent session in the redesigned new-session input.

1. Select This Computer from the environments dropdown. VS Code lets you connect to agents across different environments, but for this quickstart, you'll use the local environment.

Screenshot of selecting the local environment for the agent session.

1. Because the Agents window can operate across different projects, select the agent-quickstart folder you created earlier from the dropdown.

    If VS Code asks whether you trust the folder, select Trust.

1. Configure the following settings for the session. Keep the default values for any other options.

## 2. Build the app (cont. 2)

    | Control | Value | Short description |
    |---------|-------|-------------------|
    | Session Target | Copilot | Selects the Copilot harness and its tools and workflow for the session. |
    | Agent | Agent | Uses tools to plan, edit files, run commands, and validate the result. |
    | Language model | Copilot Fusion / Auto | Automatically selects a model based on task complexity and availability. |
    | Permissions | Manual permissions | Requests your approval for running tools or accessing resources. The agent can make file edits in your project folder. |

Screenshot of selecting the Copilot agent harness, Agent role, and Manual permissions in the redesigned new-session input.

1. Enter the following prompt and press kbstyle(Enter):

    ```prompt
    Create a task list web app in a single index.html file with embedded CSS and JavaScript. Let me add, complete, and delete tasks. Save the tasks in local storage so they persist after a page reload. Use no external libraries.
    ```

1. Follow the agent's progress and review each approval request before you accept it.

    The agent creates the index.html file and saves updates as it progresses. Approval prompts appear for actions that aren't covered by your approval settings.

    > [!TIP]
    > At any time you can stop the agent by selecting the Stop button in the chat input or steer it in another direction by sending a new prompt.

1. If the agent asks to open the index.html file in the integrated browser, select Allow in this Session. You can interact with the app directly in the integrated browser in VS Code.

Screenshot of interacting with the app in the integrated browser.

{% /tab %}
{% /tabs %}
