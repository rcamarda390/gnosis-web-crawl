---
title: "Troubleshoot AI in Visual Studio Code: Check customization diagnostics"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Troubleshoot AI in Visual Studio Code: Check customization diagnostics."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting-3.md
---

# Troubleshoot AI in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot AI in Visual Studio Code: Check customization diagnostics.

## Check customization diagnostics

Check discovery before investigating whether the model follows an instruction:

1. Select the harness and repository used by the affected session.
1. Run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)) and select Instructions.
1. Find the instructions file and check its source, location, and any reported errors.

Use the result to choose the next action:

* The file is missing: Verify the harness, file name, and supported location. Confirm that the session uses the folder containing your changes, especially if you created a new worktree.
* The file has an error: Fix the reported frontmatter or content error, then check discovery again.
* The file is discovered but not included: Check its activation rules. For pattern-based instructions, test a file that matches applyTo or Claude's paths. For Local task-based discovery, check the description. Alternatively, attach the instructions manually. Check References, where available, or inspect the request in the debug logs.
* The file is included but not followed: Resolve contradictory guidance or clarify a vague rule. Repeat a representative task in a new chat and review the changes and tool activity. Inclusion alone doesn't establish compliance.
* A prompt file is missing from the request: Prompt files are supported only in Local harness sessions feature(local-harness). Invoke the prompt file manually in chat because prompt files do not use applyTo. For a reusable workflow with a skills-compatible agent, create an [agent skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md).

For file locations, activation rules, and settings, see the [Custom instructions reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md). For a complete test procedure, see [Verify your instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md). To inspect request content and loading activity, prepare logging and reproduce the issue.

## Inspect chat interactions

Use the following tools when the basic checks pass but an agent behaves unexpectedly:

| Tool | Use it to |
|------|-----------|
| /troubleshoot | Ask the AI to analyze captured session events and answer a specific question. |
| Agent Debug Logs panel (Preview) | Follow the sequence of model requests, tool calls, customization discovery, errors, and agent activity. |
| Chat Debug view | Inspect the exact system prompt, user prompt, context, tool definitions, and tool payloads for a request. |
| Cache Explorer | Compare consecutive model requests after session metrics indicate low cache reuse. |

Prepare the session before you reproduce the issue:

* Enable the experimental setting(chat.agentHost.agentDebugLog.enabled) setting before the activity that you want to inspect. It captures events for sessions managed by the [Agent Host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md), whether you use the Chat view or Agents window. Capture is not retroactive.
* Reproduce the issue, and then select that session when you open the logs or use /troubleshoot.

> [!NOTE]
> For Local harness sessions: feature(local-harness) Enable the experimental setting(github.copilot.chat.agentDebugLog.fileLogging.enabled) setting instead. Reload the editor window before you use /troubleshoot.

To analyze a session with chat:

1. Open the Agents window.
1. Enter /troubleshoot #session in the chat input.
1. Select the session that contains the issue.
1. Add a focused question, such as which tool failed and what error did it return?, and send the request.

For detailed procedures and scenario-based guidance, see [Debug chat interactions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md).
