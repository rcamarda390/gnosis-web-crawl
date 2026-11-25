---
title: "Secure development with AI in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/security.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Secure development with AI in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security-2.md
---

# Secure development with AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/security.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secure development with AI in VS Code.

Agents can change files, run programs, and act on external services using the access available to their session. Before starting a task, choose the capabilities and access it needs. During the task, review consequential actions. Before integrating the result, check the actual changes and validation.

This guide provides a practical baseline and steps for responding to unexpected behavior. Controls differ by [agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) and execution environment. Don't assume that a setting for one harness protects another, or that completing a checklist eliminates the risk of mistakes or [prompt injection](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md).

## Recommended security baseline

1. Review a project before trusting it. Open unfamiliar projects in [Restricted Mode](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md). Check executable configuration, including tasks, hooks, and MCP server commands, before granting Workspace Trust. Workspace MCP configurations can start without a separate trust prompt after you trust the project.

1. Confirm the session's workspace and execution environment. Check the folder or worktree, harness, and whether commands run on your machine, a remote host, or in the cloud. Access and credentials apply where the tools run.

1. Choose an appropriate permission level. In Copilot sessions, Manual permissions lets you review actions that aren't already approved. Prefer one-time approval when unsure. Save an approval only when you intend to permit matching future calls. See [permission levels and approval scopes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md).

1. Restrict command access and verify it. Where supported, turn on [sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) and configure file and network access. Outbound network access is allowed by default in the Copilot sandbox. Run /sandbox policy in a Copilot session to check the effective restrictions.

1. Limit tools and credentials to the task. Review [tool sources](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) before installing or connecting them. Use credentials with only the required service permissions, and don't place secrets in prompts or shared configuration.

1. Review changes before integrating them. Inspect the resulting files and tests before committing, merging, or creating a pull request. Include changes made through terminal commands and external tools, not just those listed by an edit tool. See [review agent changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).
