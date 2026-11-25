---
title: "Manage agent sessions in VS Code: Fork a chat session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage agent sessions in VS Code: Fork a chat session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-6.md
---

# Manage agent sessions in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage agent sessions in VS Code: Fork a chat session.

## Fork a chat session

A fork retains the source conversation's history so you can explore an alternative without losing the original discussion. Type /fork to copy the full conversation, or hover over an earlier request and select Fork Conversation to include only the requests through that checkpoint.

Screenshot showing the Fork Conversation button in the checkpoint toolbar in the Chat view.

In multi-chat Copilot sessions in the Agents window, the fork opens as a nested session. In single-chat sessions and harnesses without multiple-chat support, it opens as a separate session. A Copilot worktree session's fork uses the original worktree, so forking doesn't isolate code changes.

In a mixed-harness session, a fork keeps the source chat's harness, model, and permission settings, even if the parent session uses another harness.

Supported Agent Host sessions, such as Copilot, also accept these forms in either interface:

| Command | Result |
|---|---|
| /fork <title> | Name the fork without sending a prompt. |
| /fork prompt <prompt> | Fork and immediately send the prompt and attached context. |

For example:

```prompt
/fork prompt Compare this design with an event-driven approach. Do not change any files.
```

A prompted fork uses the source conversation's agent and model, not new input-picker selections. An explicit title is retained. Otherwise, the fork can receive an automatically generated title based on the original title and new prompt.

## Ask side questions

When asking about a specific part of a response, choose whether to keep the follow-up in the current conversation or start a side chat. Side chats are available in supported Copilot and Claude sessions in both interfaces.

{% tabs id="chat-surface" %}
{% tab label="Agents window" %}

Select text in an agent response to open the selection menu (Experimental), then choose:

* Quote: Append the selected text as a Markdown block quote to the current chat input, preserving any existing draft. Add your question and send it to continue in the same conversation. Selecting Quote doesn't automatically send a message.
* Ask in a Side Chat: Enter your question in Ask Question and press kbstyle(Enter). A new side chat opens beside the source conversation with the selected fragment as context.

If the selection shows Ask Question directly, enter the question there to start a side chat. The setting(chat.agentSessions.responseSelectionMenu.enabled) setting controls whether the selection menu appears and is on by default.

{% /tab %}
{% tab label="Chat view" %}

Select text in an agent response, right-click it, and select Ask in Side Chat.... Enter your question in Ask Question and press kbstyle(Enter). The side chat opens in an adjacent editor. Unlike the Agents window, selecting text doesn't automatically open a menu.

{% /tab %}
{% /tabs %}

In either interface, you can also type /btw <question> to start a side chat from the latest turn, including a response in progress, without selecting a fragment.

A side chat inherits the source conversation's agent, model, and context through the source turn. Inherited messages aren't shown in its transcript. The question and answer stay in the side chat rather than the source conversation. Side chats favor explanation unless you ask for changes or actions.

Side chats aren't available for Local harness sessions feature(local-harness) or sessions from the OpenAI Codex extension.
