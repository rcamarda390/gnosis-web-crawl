---
title: "Understand trust and safety for AI agents: What sandboxing does not cover"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/trust-and-safety.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand trust and safety for AI agents: What sandboxing does not cover."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety-3.md
---

# Understand trust and safety for AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/trust-and-safety.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand trust and safety for AI agents: What sandboxing does not cover.

## What sandboxing does not cover

Agent sandboxing is an added layer for the processes it covers. It is not a virtual machine or user-account boundary, a standalone security boundary, or a replacement for endpoint security. The sandbox does not protect credentials that you explicitly inject. Developer-tool configuration and caches, allowed paths, unrestricted or local network access, unsandboxed fallback, and bypass also weaken its isolation.

Built-in and other non-process tools are not covered by the process sandbox. The agent's read, edit, and write tools use VS Code's permission system directly.

Use the [review flow](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) and [sensitive file protection](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) to control these operations.

Other forms of isolation serve different purposes:

* A [Git worktree](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md) separates code changes. It doesn't restrict commands, network access, or access to other files.
* A [Dev Container](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) provides a containerized development environment. Its access to the host and network depends on mounts, permissions, and networking configuration.

Neither replaces the applicable permission controls or your review of the result.

## Related resources

* [AI security considerations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)
* [Terminal sandbox configuration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md)
* [Reviewing code edits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md)
