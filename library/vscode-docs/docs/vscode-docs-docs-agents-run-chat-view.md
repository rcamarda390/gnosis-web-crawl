---
title: "Use the Chat view"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/chat-view.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Chat view."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view-2.md
---

# Use the Chat view

> Source: https://code.visualstudio.com/docs/agents/run/chat-view.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Chat view.

The Chat view runs agents beside your code in the main Visual Studio Code window. Use it when you want to collaborate over code in the current workspace while keeping the editor, debugger, tests, terminals, extensions, and notebooks available alongside the conversation.

Start with a question about your project, ask for a change when you're ready, and inspect the result alongside your code. This article shows how to start a session, work with the agent, and arrange chat around your editor. To compare this approach with coordinating tasks in the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md), see [Choose how you work](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Get started with agents">
Follow a hands-on tutorial to build an app with AI agents in VS Code.

* [Start agentic coding tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial.md)

</div>

## Prerequisites

* Visual Studio Code installed. [Download VS Code](https://code.visualstudio.com/download).
* Access to an AI model through a supported setup:
    * For models provided by GitHub Copilot, [set up GitHub Copilot in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md).
    * To use Anthropic Claude, OpenAI Codex, or your own model credentials for supported workflows, review the [agent harness authentication options](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) and [language model setup](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

## Open the Chat view

The Chat view opens in the Secondary Side Bar, next to your editor. To open the Chat view, use one of the following methods:

* Select the Chat menu in the VS Code title bar, and then select Open Chat.

* Use the keyboard shortcut kb(workbench.action.chat.open).

* Run code chat from the command line to start chat from outside VS Code. Learn more about [starting chat from the command line](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md).

## Start a session

> [!NOTE]
> Claude and Codex harnesses are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits them. Contact the IT team that deployed the settings to discuss access.

1. Open the project you want to work on and select New Chat (+) or press kb(workbench.action.chat.newChat).

1. Before you send the first prompt, choose a Session Target, Agent, Language model, and Permissions in the chat input. Available choices depend on your account, installed providers, and organization policies.

    For a first coding task, follow the [agents quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md) with Copilot, Agent, Auto, and Manual permissions. To use another setup, [compare agent harnesses](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

1. Enter a question or describe the task, and press kb(workbench.action.chat.submit).

### Start a Copilot CLI session

To start a new GitHub Copilot CLI conversation from the editor, use one of these options:

* Open the GitHub Copilot CLI terminal profile.
* Run Chat: New Copilot CLI Session from the Command Palette (kb(workbench.action.showCommands)).
* Enter copilot in an integrated terminal.

If the CLI isn't installed, copilot offers to install it. You can also add the command to PATH during [macOS configuration](by-subject/vscode-docs/docs/vscode-docs-docs-setup-mac.md) or [Windows setup](by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows.md).

The new session appears in the sessions list. To continue an existing conversation instead, use [Resume in Terminal](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md), where available.

If you already have a conversation running in the CLI, [continue it in the Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) with /code (Experimental).
