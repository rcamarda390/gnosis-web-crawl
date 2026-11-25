---
title: "AI features cheat sheet: Stay in control"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI features cheat sheet: Stay in control."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-features-cheat-sheet.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-features-cheat-sheet-3.md
---

# AI features cheat sheet

> Source: https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI features cheat sheet: Stay in control.

## Stay in control

> [!IMPORTANT]
> Agents can save edits directly to your project. Manual permissions does not ask for confirmation for every file edit. Review the [security baseline](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md) before working on an existing project.

| I need to... | Action |
|---|---|
| Choose which actions require approval | Select a [permission level](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) in the chat input. Keep Manual permissions for an interactive first task. |
| Review changes | In the Chat view, open a changed file and use [Keep or Undo](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) to accept or revert individual tracked edits. Edits are already saved. In the Agents window, inspect diffs and provide inline feedback in Changes. |
| Redirect or stop a request | Use the Send dropdown to [steer, queue, or stop and send](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md). Use Stop to cancel without sending another message. |
| Undo file changes | Hover over an earlier request and select [Restore Checkpoint](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) to restore affected files and chat history. |
| Restrict terminal access | Use [agent sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md). |
| Keep agent execution off my machine | Run the task on a [remote host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) or in a [cloud session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions). Review permissions for that environment. The agent can still change its files and access connected services. |

Stopping doesn't undo completed work. Checkpoints don't reverse terminal commands or changes to external services. If you're unsure how to recover, follow [Get an agent back on track](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md).

## Shortcuts and common commands

<a name="terminal"></a>

### Keyboard shortcuts

| Action | Shortcut |
|---|---|
| Open the Chat view | kb(workbench.action.chat.open) |
| Start a new chat with focus in the Chat view | kb(workbench.action.chat.newChat) |
| Open inline chat with focus in the editor | kb(inlineChat.start) |
| Open [terminal inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md) with focus in the terminal | kb(workbench.action.terminal.chat.start) |
| Open [Quick Chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md) | kb(workbench.action.quickchat.toggle) |
| Accept an inline suggestion in the editor | kb(editor.action.inlineSuggest.commit) |
| Dismiss an inline suggestion in the editor | kb(editor.action.inlineSuggest.hide) |

For spoken interaction, see [Voice Mode](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md) feature(voice-mode) and [built-in dictation](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md) feature(built-in-dictation).

### Slash commands

These commands work in Copilot harness sessions. Type / in the chat input to see available commands and installed skills.

| Command | Purpose |
|---|---|
| /plan <task> | Research the task and propose a plan before implementation. |
| /compact | [Summarize earlier conversation context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md). |
| /fork | [Copy the conversation with its history](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) to explore another approach. Forking doesn't isolate file changes. |
| /automate | [Create a recurring automation from a completed task or a new idea](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md) in the Agents window. |
| /<skill-name> | [Run an installed skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) by name. |

<a name="add-context-to-your-prompt"></a>
