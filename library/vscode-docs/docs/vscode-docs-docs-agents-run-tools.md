---
title: "Use tools with agents"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use tools with agents."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools-2.md
---

# Use tools with agents

> Source: https://code.visualstudio.com/docs/agents/run/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use tools with agents.

Tools let an agent inspect your project and check results instead of only suggesting code or commands for you to apply. For example, it can read the implementation behind a failing test, make a change, and run the test to check whether the change works.

This guide explains how to work with tools in a Copilot harness session, review their results, and change which capabilities are available. For other harnesses, check their [supported tools and setup requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). Existing Local harness workflows have separate compatibility guidance.

Three controls serve different purposes:

* Tool availability determines which tools the agent can choose from.
* A tool reference in your prompt directs the agent to a particular available tool.
* Tool approval determines whether a specific call can run without your confirmation. Making a tool available or referencing it doesn't bypass [approvals and permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md).

For background on built-in tools, extension tools, and Model Context Protocol (MCP) tools, see [Tools concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools.md).

## Use tools in a request

By default, the agent chooses from the available tools based on your request and the current context. You don't need to select a tool for every step.

1. In the chat input, select the Copilot harness and an agent that can implement changes, such as Agent.

1. Describe your goal and how the agent should verify its work. For example:

    ```prompt
    Find the cause of the failing tests in this project, fix it, and run the relevant tests to verify the change.
    ```

    To request a particular tool, type # in the chat input and select an available tool. Names depend on the harness, and not every built-in tool supports a reference. If it isn't listed, describe the action you want instead.

    The # picker also lets you [attach context such as files and editor selections](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md), which supplies information rather than requesting a tool action.

1. Follow the tool calls in the conversation. Expand a call to inspect its inputs and output. When the task is complete, review the agent's response, code changes, and validation results.

## Review tool calls and results

If an approval prompt appears, review the tool's inputs and the command, file, or destination it will act on. Choose Allow Once to approve that call, or Skip to decline it. In Copilot sessions, generic and terminal confirmations don't let you edit the parameters. If an action is wrong, skip it and tell the agent what to change.

Not every tool call prompts. Your permission level, runtime decisions, and saved approvals affect whether a call needs review. Use [Manage approvals and permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) to configure those decisions. Review the results even when a call runs automatically.

<details>
<summary>Change how tool calls are grouped in chat</summary>

Use the experimental setting(chat.agent.thinking.collapsedTools) setting to change the grouping: off keeps tools separate, withThinking groups them with reasoning when available, and always groups them. When setting(chat.agent.thinkingStyle) is collapsed, reasoning and grouped calls can appear in separate collapsible sections.

</details>

<a name="select-tools-for-a-request"></a>
<a name="manage-tool-availability-for-copilot"></a>
