---
title: "Use chat in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/chat/chat-overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use chat in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview-2.md
---

# Use chat in VS Code

> Source: https://code.visualstudio.com/docs/chat/chat-overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use chat in VS Code.

Chat in Visual Studio Code lets you use natural language for interacting with AI agents. Ask questions about your code, get help understanding complex logic, generate new features, fix bugs, and more, all through a conversational interface.

This article describes interaction mechanics shared by chat surfaces in VS Code, including how to send and steer requests, add context, generate and edit images, navigate a conversation, and personalize the chat display. For an introduction to AI workflows, agents, and the available interfaces, see [Build with AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Get started with agents">
Follow a hands-on tutorial to build an app with AI agents in VS Code.

* [Start agentic coding tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial.md)

</div>

## Choose where to chat

The interaction mechanics in this article apply to the Chat view, chat editor tabs, and the Agents window. Both the Chat view and the Agents window run agents. To choose between collaborating over code in your current workspace and coordinating work across projects, see [Choose how you work](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

For lightweight interactions, use [inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md) to edit code or get terminal suggestions in place, or open [Quick Chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md) for a temporary conversation.

## Send a chat request

Type your message in the chat input box and press kbstyle(Enter) or select the Send button. The agent can answer questions, analyze your code, run tools, make changes, and respond with a summary. You can then continue the conversation with follow-up messages. For example, you might ask an agent to make this change:

```prompt
Add input validation to the signup form
```

For a hands-free conversation, start [Voice Mode](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md) from the chat input. Voice Mode listens for follow-up requests and reads the agent's responses aloud. feature(voice-mode)

To give extra project-specific context, you can add context to your prompt by referencing files, symbols, or other information with #-mentions.

For common tasks, you can use slash commands as shortcuts for frequently used prompts or to invoke [agent skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md). Type / in the chat input to see all available commands.

You can run multiple sessions in parallel and switch between them without losing context. Learn more in [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

Each session has controls that shape how the agent responds: Session Target, Agent, Language model, and Permissions. Learn how to [compare agent harnesses](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) and [select one for a session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

> [!TIP]
> To get the best results, be specific about what you want, provide relevant context, and write clear instructions. For more information, see Get better responses.

## Run terminal commands from chat

Start a message with ! to run a terminal command directly from the Chat view or Agents window. The ! must be the first character and must be followed by a command.

For example, enter the following message to run your tests:

```shell
!npm test
```

The command runs immediately in the session's default shell, without sending the message to the agent or asking for approval. It uses the session folder or worktree as the working directory. The command output and exit status appear in the chat transcript.

> [!NOTE]
> The ! command isn't available in Local harness sessions feature(local-harness), cloud sessions, or extension-based agent integrations. Use the [integrated terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-getting-started.md) to run commands yourself instead.
