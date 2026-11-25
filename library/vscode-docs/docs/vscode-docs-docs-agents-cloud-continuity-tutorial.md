---
title: "Tutorial: Continue a cloud agent session in your terminal"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/cloud-continuity-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Continue a cloud agent session in your terminal."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-cloud-continuity-tutorial-2.md
---

# Tutorial: Continue a cloud agent session in your terminal

> Source: https://code.visualstudio.com/docs/agents/cloud-continuity-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Continue a cloud agent session in your terminal.

Start an agent task in Visual Studio Code, close the application, and continue the same conversation from GitHub Copilot CLI in a regular terminal. The agent runs in a managed cloud environment, so your development machine doesn't need to stay online for the task to run.

In this tutorial, you ask an agent to explore one of your private repositories and suggest improvements. Then you connect from your terminal and turn one suggestion into an implementation plan without repeating the repository context. You don't need to clone the repository, install its dependencies, or change any code.

If you haven't worked with agents before, start with the [agents quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md).

## Prerequisites

* [Install VS Code](https://code.visualstudio.com/download) and [set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md).
* Use a GitHub account with access to cloud sessions. Availability depends on your account and organization.
* Have an existing repository on GitHub.com.
* Ensure the setting(chat.agentHost.cloudSandbox.enabled) setting is on in VS Code.
* [Install the latest Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli). Choose a native installation option if you don't already have Node.js. Your account and organization must allow CLI access and cloud connections.

> [!NOTE]
> Requests use your Copilot plan's allowance. Review [AI credits and model costs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) before starting.

## 1. Choose a repository

Choose a repository from your own projects that is available for cloud sessions. Pick a small project or focus on one feature to keep the exploration manageable.

The task only reads repository files and returns its findings in the conversation. You don't need to install dependencies or run the project for this walkthrough.

The cloud session works with the code available on GitHub.com. Uncommitted changes, local dependencies, and files that exist only on your computer aren't copied to the cloud environment.

## 2. Start the task in a cloud session

A cloud session provides an isolated environment for the agent to explore the repository without affecting your local setup. It runs on GitHub's infrastructure.

1. In VS Code, select Open in Agents in the title bar to open the Agents window.

1. Select New to start a session.

1. Choose the Cloud environment from the environment dropdown, then select Work in Repository from the workspace dropdown, and choose your private repository.

Screenshot of selecting the cloud environment and repository.

1. Keep other options at their defaults.

1. Enter the following prompt:

    ```prompt
    Explore this repository to help me understand where to make a small contribution.

    1. Summarize the project's purpose and main directories.
    2. Trace one main feature from its entry point or data source to its output.
    3. Suggest three small improvements, numbered so I can refer to them later.

    Cite the relevant file paths for the explanation and each suggestion.
    Don't edit files, install dependencies, execute project code, or create
    issues or pull requests. Return your findings in this conversation.
    ```

    To focus the exploration, add the name of a feature you're interested in and ask the agent to trace how it works.

1. Wait for the cloud environment to connect and for the agent to start working. Review any approval requests before accepting them.

1. Note the session title so you can recognize it in the CLI, then close the VS Code application.

This task starts in the cloud. Connecting from another app doesn't move a local session or upload a local workspace. Because a cloud session runs on the remote cloud infrastructure, it is independent of your local application state. Closing the application doesn't stop cloud execution.
