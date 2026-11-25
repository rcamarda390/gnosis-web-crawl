---
title: "Use tools with agents: Interact with the browser"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use tools with agents: Interact with the browser."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools-5.md
---

# Use tools with agents

> Source: https://code.visualstudio.com/docs/agents/run/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use tools with agents: Interact with the browser.

## Interact with the browser

Browser tools let an agent validate a web application by interacting with pages, inspecting page content and console errors, and checking the result of a change. The integrated browser tools are built into VS Code and don't require an external MCP server.

```prompt
Start the app, open it in the browser, and test the password reset flow.
Fix any issues you find and repeat the flow to verify the fix.
```

The agent can use the integrated browser in VS Code or drive an external browser through the browser use extension. See [Use browser tools with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md) for setup, page sharing, remote sessions, and privacy controls.

## Coordinate work across sessions

In Copilot and Claude sessions, agents can create new sessions, inspect their status and recent context, and send follow-up messages. These tools are also available with the [experimental Codex integration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

Tell the agent how the work relates to your current task and where it should run:

* Related work: request a nested session that shares your current workspace and checkout. For example, delegate research while keeping the main conversation focused on implementation.

* Independent work: request a separate session. Specify a workspace and ask for a new worktree if its edits must be isolated. For research that doesn't need project files, request a session without a workspace.

For related, read-only work:

```prompt
Create a nested session under this session that reuses the current workspace and checkout to review the authentication flow. Do not modify files.
```

For isolated implementation:

```prompt
Create an independent session in the vscode workspace with a new worktree to implement and test the authentication change.
```

Sending a message can start work in another session. Review the target and requested action when an approval prompt appears; whether it prompts depends on the applicable permissions. Select Open Session in a tool result to follow the work. For reviewing and finishing sessions yourself, see [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

<details>
<summary>Session creation and messaging limits</summary>

The experimental setting(chat.agentHost.agentOrchestrationLimits) setting defaults to on. It limits session and chat creation, messaging within a sliding one-hour window, and recursive creation depth. Reaching a limit doesn't interrupt work already running.

Setting it to off removes these limits without changing approval requirements or input validation. Changes apply without restarting the Agent Host.

</details>

## Control desktop applications

feature(computer-use)

Use computer use when a task needs a desktop application that the agent's other tools can't reach. For web applications, use browser tools instead.

Computer use is available for local [Copilot harness sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) on macOS and Windows. It isn't available for the Local, Claude, or Codex harnesses, Linux, or remote or cloud hosts.

For shared capabilities, permission controls, and limitations, see [GitHub's computer use guide](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/computer-use).

> [!CAUTION]
> Computer use can read and change content in applications outside your workspace. Review requested access and avoid exposing sensitive information. See [GitHub's computer use security guidance](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/computer-use#limitations-and-risks) for limitations and responsible use.
