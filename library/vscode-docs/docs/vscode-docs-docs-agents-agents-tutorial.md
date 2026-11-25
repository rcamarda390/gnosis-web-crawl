---
title: "Tutorial: Agentic coding in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agents-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Agentic coding in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial-2.md
---

# Tutorial: Agentic coding in VS Code

> Source: https://code.visualstudio.com/docs/agents/agents-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Agentic coding in VS Code.

In this tutorial, you build a personal portfolio page with AI agents in Visual Studio Code. You describe what you want in natural language, and an agent creates and edits files. You then review and test the result. The app uses HTML, CSS, and JavaScript, so you don't need to install any runtimes or build tools.

You start in the Agents window to create the app, then continue the same session in the Chat view to refine it alongside your code. Along the way, you learn to open a project folder, preview your app in the integrated browser, and review and commit changes with Git.

{% action-card title="Learn VS Code editor features" display="inline" %}
Get familiar with the VS Code user interface, editing features, and key productivity tools.

* [Start the VS Code editing tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial.md)

{% /action-card %}

## Prerequisites

* [Download and install Visual Studio Code](https://code.visualstudio.com/download).

* [Enable AI features in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-getstarted-overview.md)

    If you use GitHub Copilot, learn more about [AI credits and model costs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) and [what happens when you reach a limit](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md).

* [Install Git](https://git-scm.com/)

## 1. Create a project folder

Agents work in the context of a folder, also referred to as a *workspace* in VS Code. You start by creating a folder for your project. Start by creating an empty folder for the tutorial app and enabling Git version control to track your changes.

1. On your computer, create a new folder named myportfolio.

    ```bash
    mkdir myportfolio
    ```

1. Put the folder under Git version control to track changes. Open a terminal and run the following commands:

    ```bash
    cd myportfolio
    git init
    ```

## 2. Build features with the Agents window

{% action-card title="Explore the Agents window" display="sidebar" %}
Use the Agents window to run and monitor agent sessions across your projects from a single place in VS Code.

* [Learn about the Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md)

{% /action-card %}

The Agents window is a dedicated window in VS Code that is optimized for working with agents across all your projects without needing to open a separate VS Code window for each one.

In this part, you open your folder in the Agents window and task an agent to build your portfolio page.

## Open the Agents window

1. In VS Code, select the Open in Agents button in the VS Code title bar.

    You can also open the Agents window from the VS Code welcome page, or run the Chat: Open Agents window command from the Command Palette (kb(workbench.action.showCommands)).

Screenshot of the Open in Agents button in the VS Code title bar.

1. If you're prompted to sign in, use the GitHub account that has access to GitHub Copilot. This tutorial uses the Copilot agent harness. To use your own provider credentials for supported workflows, review the [agent harness authentication options](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).
