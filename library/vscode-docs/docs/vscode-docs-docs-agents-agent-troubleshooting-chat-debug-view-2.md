---
title: "Debug chat interactions: Instructions or a prompt file are not applied"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debug chat interactions: Instructions or a prompt file are not applied."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view-3.md
---

# Debug chat interactions

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debug chat interactions: Instructions or a prompt file are not applied.

## Instructions or a prompt file are not applied

Custom instructions and prompt files enter a request in different ways. Prepare logging before reproducing the issue, then distinguish discovery, inclusion, and adherence:

1. [Check customization discovery](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md) for the affected harness and repository. Confirm that the file is listed and has no errors.
1. Check [instruction activation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md). For pattern-based guidance, verify applyTo or Claude's paths. For Local task-based discovery, check the description. If you attached the file manually, confirm that it was attached to the request you are inspecting.
1. For a prompt file, verify that the session uses the Local harness feature(local-harness) and that you invoked the file manually. Prompt files are supported only in Local harness sessions. For a workflow that you want to reuse with a skills-compatible agent, create an [agent skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md). For details, see [Use prompt files](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files.md).
1. Check Discovery events in the Agent Debug Logs to see whether a customization was loaded, skipped, or rejected.
1. Where request details are available, inspect the Chat Debug view for the instruction content or file-read results. For Local sessions, check the System prompt for custom instructions and the User prompt for an invoked prompt file. The response's References section, where available, is another inclusion check.
1. If the content reached the model but the result doesn't follow it, check for conflicting or unclear guidance. Correct the relevant issue, repeat the task in a new chat, and compare the actual changes and tool activity.

## Agent Debug Logs panel

The Agent Debug Logs panel shows a chronological record and aggregate metrics for chat sessions. It also provides a flow chart for agent orchestration and access to the Cache Explorer.

Open the panel in either of these ways:

* Select the ellipsis (...) menu in the Chat view, and then select Show Agent Debug Logs.
* Run Developer: Open Agent Debug Logs from the Command Palette.

The panel includes current and historical sessions. Persisted logs are stored locally.

## Logs view

The Logs view lists session events with their timestamp, type, and summary. Expand an event to inspect details such as the system prompt for a model request or the input and output for a tool call.

Screenshot showing events in the Agent Debug Logs panel.

Switch between a flat list and a tree grouped by subagent. Use the filters to focus on events such as model requests, tool calls, discovery, or errors.

## Summary view

The Summary view reports aggregate information such as tool calls, token usage, errors, and total duration. Use these metrics to identify which part of a session needs deeper investigation.

Screenshot showing aggregate session metrics in the Agent Debug Logs Summary view.

To open the Summary view:

1. Open the Agent Debug Logs panel for the affected session.
1. Select the session description in the breadcrumb at the top of the panel.

From the Summary view, select View Logs, Agent Flow Chart, or Cache Explorer to open the corresponding view.

## Agent flow chart view

The Agent flow chart view visualizes the sequence of interactions between agents and subagents. Use it to identify which agent delegated an action and where a workflow stopped.

Screenshot showing agent and subagent interactions in the Agent Flow Chart.

To open the flow chart:

1. Open the Summary view for the affected session.
1. Select Agent Flow Chart.
1. Pan or zoom the chart, and select a node to inspect that event.
