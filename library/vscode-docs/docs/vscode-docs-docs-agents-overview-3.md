---
title: "Build with AI in VS Code: Stay in control"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Build with AI in VS Code: Stay in control."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview-2.md
---

# Build with AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Build with AI in VS Code: Stay in control.

## Stay in control

AI can produce incorrect code or misunderstand your intent. You remain responsible for deciding which changes reach your codebase.

* Review before integrating. Agents can save edits directly to the session folder or worktree. [Review the diff and validate the result](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) before you commit or merge changes.
* Control actions and redirect work. Use [permissions and approvals](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) to decide which actions require confirmation. You can [steer or stop a request](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md), but stopping doesn't undo completed actions or changes to external services.
* Understand isolation. A Git worktree keeps code changes separate, but isn't a security boundary. For file system and network restrictions on agent-run terminal commands, review the [platform-specific sandboxing options](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md).

Before using agents on an existing project, review the [recommended security baseline](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md). On a managed device, your organization might restrict available agents, models, and tools through [enterprise AI policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md). If agents don't appear in chat, review the [availability troubleshooting steps](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md).

For keyboard, screen reader, and low-vision workflows, learn how to use the [Accessible View and other accessibility features](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md).

## Next steps

* [Apply agent best practices to your project](by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md).
* [Compare quality, reliability, and AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md).
