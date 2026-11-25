---
title: "Get an agent back on track: Redirect a running request"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Get an agent back on track: Redirect a running request."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track-3.md
---

# Get an agent back on track

> Source: https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Get an agent back on track: Redirect a running request.

## Redirect a running request

While a request is running, type your correction in the chat input box. The Send button menu becomes available after you type a message. Open the menu and choose how the new message should affect the current request:

* Select Steer with Message when the current actions are safe, but the agent needs a different approach. The agent finishes the active tool call, stops the current response, and processes your correction.

* Select Stop and Send when the agent should not continue the current request. VS Code cancels the request and sends your new message immediately.

For example, steer an agent before it makes more edits:

```prompt
Do not change the database schema or add dependencies. Stop editing after the current tool call. Explain why the existing API tests fail, then propose a fix limited to src/api. Wait for my approval before changing files.
```

If an action presents an immediate risk, stop it and ask the agent to report the current state:

```prompt
Stop. Do not run deployment commands or modify external services. Summarize the commands and tool calls that already completed, list their effects, and wait for further instructions.
```

Steering or stopping a request does not undo actions that already completed. Review the current changes and restore a checkpoint if you need to rewind workspace files.

Learn more about [sending messages while a request is running](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md).

## Correct a completed response

When the response is complete, choose how much of the conversation and work to keep.

### Send a focused follow-up

Keep the current work when the overall approach is correct. Describe the observed mismatch, the expected result, the boundaries of the correction, and how to verify it:

```prompt
The new test passes, but the existing pagination test now fails because the response shape changed. Keep the public API unchanged. Update only the pagination calculation, run the complete API test suite, and report the test results.
```

If the agent repeats the same unsuccessful action, require analysis before another attempt:

```prompt
Do not rerun the unchanged command. Summarize the first error, identify which assumption the error disproves, and propose two different recovery options. Do not edit files or run commands until I choose an option.
```

### Edit an earlier request

Edit a previous request when its wording introduced the wrong requirement or omitted an important constraint. When you edit and resend a request, VS Code reverts workspace file changes from that request and all subsequent requests, then processes the revised prompt.

Before you edit the request, review the affected changes so you understand which work will be removed. Select the prompt in the conversation, modify its text, and resend it. Learn more about [editing a previous chat request](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).
