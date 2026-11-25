---
title: "Debug chat interactions: Cache Explorer view"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debug chat interactions: Cache Explorer view."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view-2.md
---

# Debug chat interactions

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debug chat interactions: Cache Explorer view.

## Cache Explorer view

The Cache Explorer compares consecutive model requests and marks their first divergence. Use it only after the Summary view reports low cache reuse together with unexpected duration or input token usage.

Screenshot showing the Cache Explorer comparison for two model requests.

For interpretation and verification steps, see [Diagnose prompt caching with the Cache Explorer](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-cache-explorer.md).

## Analyze debug events with chat

Attach a snapshot of the current session events to chat when you want the AI to answer a focused question about token usage, loaded customizations, tool calls, errors, or duration.

1. Open the Logs view for the affected session.
1. Select the sparkle icon in the upper-right corner of the Agent Debug Logs panel.
1. Ask a focused question about the attached events.

Alternatively, enter /troubleshoot followed by a question. For example:

```prompt
/troubleshoot Which customizations were loaded, and did any fail?
```

For a session in the Agents window, enter /troubleshoot #session, select the session, and then add your question.

## Export and import sessions

Export a session to an OpenTelemetry JSON file in OTLP format when you need to retain the evidence or analyze it with another supported tool.

To export a session:

1. Open the Agent Debug Logs panel and select the session.
1. Select the Export icon in the upper-right toolbar.
1. Choose a location for the JSON file.
1. Review the exported content before sharing it.

To inspect a previously exported session:

1. Select the Import icon in the upper-right toolbar.
1. Select an exported Agent Debug Log JSON file.
1. Use the Summary and Logs views to inspect the imported session.

## Chat Debug view

The Chat Debug view shows the request and response details for each model interaction. Use it to verify which instructions, context, messages, and tool definitions reached the model.

### Open the Chat Debug view

Open the view in either of these ways:

* Select the overflow menu in the Chat view, and then select Show Chat Debug View.
* Run Developer: Show Chat Debug View from the Command Palette.

Screenshot showing the prompt, context, and response details in the Chat Debug view.

### Read the debug output

Each interaction contains expandable sections:

| Section | What it shows | What to check |
|---------|---------------|---------------|
| System prompt | Instructions that define the model's behavior, capabilities, and constraints. | Verify that expected custom instructions and agent definitions appear. |
| User prompt | The prompt sent to the model. | Confirm that prompt text and resolved references are present. |
| Context | Files, symbols, and other attached context. | Check whether the task's required context is present and relevant. |
| Response | The response returned by the model. | Determine whether the model returned complete content or an error. |
| Tool responses | Inputs and outputs for tools invoked during the request. | Verify that each tool received the expected input and returned a usable result. |

## Verify the diagnosis

After you identify a likely cause:

1. Change one relevant condition, such as a file pattern, server configuration, context attachment, or tool selection.
1. Repeat a comparable request.
1. Inspect the same event or request section.
1. Confirm that both the diagnostic evidence and the user-visible result changed as expected.

If the evidence does not change, restore the previous configuration and investigate the next likely cause.

## Related resources

* [Troubleshoot AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md)
* [Add context to chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md)
* [Security considerations for using AI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)
