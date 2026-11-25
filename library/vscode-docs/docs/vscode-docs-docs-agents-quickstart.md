---
title: "Quickstart: Complete your first task with an agent"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/quickstart.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Quickstart: Complete your first task with an agent."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart-2.md
---

# Quickstart: Complete your first task with an agent

> Source: https://code.visualstudio.com/docs/agents/quickstart.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quickstart: Complete your first task with an agent.

In this quickstart, you use an AI agent in Visual Studio Code to build a small web app from a natural-language prompt. You then review the generated code, let the agent validate the app with browser tools, and verify the result yourself.

The app uses a single HTML file, so you don't need to install runtimes or build tools.

## Prerequisites

* [Download and install Visual Studio Code](https://code.visualstudio.com/download).

* [Set up GitHub Copilot in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md).

    This quickstart uses Copilot with the recommended session settings shown below. You don't need to compare models or configure additional tools first.

> [!NOTE]
> Requests in this quickstart use AI credits from your Copilot plan. Copilot Free includes a monthly allowance. Open the Copilot status dashboard from the Status Bar to monitor your monthly usage. Learn more about [AI credits and model costs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) and [what happens when you reach a limit](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md).

## 1. Create a project folder

Start by creating an empty folder for the quickstart app. In the next section, you open this folder in VS Code and ask an agent to build the app.

Run the following command in your terminal to create the folder:

```bash
mkdir agent-quickstart
```

## 2. Build the app

For your first task, follow the Chat view tab to work with the agent alongside your code in the editor.

If you prefer a dedicated window for agent tasks across projects, follow the Agents window tab instead. Both paths build the same app.

{% tabs id="agent-surface" %}
{% tab label="Chat view" %}

1. In VS Code, select File > Open Folder from the menu, and then open the agent-quickstart folder.

    If VS Code asks whether you trust the folder, select Manage from the notification, and then select Trust.

Screenshot of trusting the folder in VS Code.

1. Open the Chat view with kb(workbench.action.chat.open), and then select + to start a new chat.

Screenshot of opening a new chat in the Copilot Chat view.

1. Configure the following settings for the chat session. Keep the default values for any other options.

    | Control | Value | Short description |
    |---------|-------|-------------------|
    | Session Target | Copilot | Selects the Copilot harness and its tools and workflow for the session. |
    | Agent | Agent | Uses tools to plan, edit files, run commands, and validate the result. |
    | Language model | Auto | Automatically selects a model based on task complexity and availability. |
    | Permissions | Manual permissions | Requests your approval for running tools or accessing resources. The agent can make file edits in your project folder. |

Screenshot of selecting the Copilot agent harness and the Agent role with Manual permissions.

1. Enter the following prompt and press kbstyle(Enter):

    ```prompt
    Create a task list web app in a single index.html file with embedded CSS and JavaScript. Let me add, complete, and delete tasks. Save the tasks in local storage so they persist after a page reload. Use no external libraries.
    ```

1. Follow the agent's progress and review each approval request before you accept it.
