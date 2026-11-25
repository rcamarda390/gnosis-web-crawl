---
title: "Secure development with AI in VS Code: Limit access for the task"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/security.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Secure development with AI in VS Code: Limit access for the task."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security-3.md
---

# Secure development with AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/security.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secure development with AI in VS Code: Limit access for the task.

## Limit access for the task

Choose a control based on what you want to limit:

| Your goal | Control to use | Important limit |
|---|---|---|
| Review actions before they run. | [Permission levels and tool approvals](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md). | Manual permissions doesn't prompt for every action. Runtime decisions, rules, and saved approvals can permit calls automatically. |
| Stop offering an optional capability. | [Tool availability](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) or the [MCP server controls](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md). | Not every built-in tool can be deselected. A tool selection is different from approving its actions. |
| Restrict command access to files or networks. | [Agent sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md). | It covers supported processes, not every tool. Developer-tool directories and credentials can add access beyond the workspace. |
| Ask before supported edits to sensitive files. | [Sensitive-edit approval](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md). | It isn't a file-read restriction or a guarantee against changes from commands and other tools. Auto-approval modes can bypass these checks. |
| Keep concurrent code changes separate. | [Separate worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md). | A worktree separates working files, not access to the machine or external services. |

If a sandboxed command is blocked, review the path or destination it needs. Prefer [narrow additional access](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) over running the command outside the sandbox. Approval to run a command doesn't expand its sandbox access.

## Review executable customizations

Extensions, plugins, MCP servers, skills, and [hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) can include code that runs in your environment. Review the publisher, source, requested access, and configured commands before using them. Trusting a publisher or connecting a server doesn't establish that every tool result is safe.

Workspace .vscode/mcp.json and .mcp.json configurations inherit Workspace Trust. Review them before trusting the repository, including changes made by others. For servers from other sources, review any separate [MCP trust prompt](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md).

A hook can inspect an action or record events, but its coverage and failure behavior matter. Don't treat a custom hook as a universal permission check or a complete audit trail. Use [the supported hook contract](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) and test the behavior you depend on. Instructions guide the model; they aren't an enforcement boundary.
