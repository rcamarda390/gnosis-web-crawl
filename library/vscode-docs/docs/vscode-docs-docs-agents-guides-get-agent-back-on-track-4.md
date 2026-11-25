---
title: "Get an agent back on track: Start a new session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Get an agent back on track: Start a new session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track-3.md
---

# Get an agent back on track

> Source: https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Get an agent back on track: Start a new session.

## Start a new session

Start a new session when:

* The goal changed into a different task.
* The work belongs in another project.
* You need a separate folder or worktree to keep code changes independent.

Starting a new session doesn't undo file changes. Review or restore the workspace first, then provide a concise prompt with the current state, accepted decisions, constraints, and validation criteria.

## Diagnose repeated failures

If the agent understands the task but can't make progress, stop automatic retries and investigate the underlying failure.

1. Ask the agent to report the exact command or tool that failed, the first error, and the evidence it used to diagnose the error.
1. Verify prerequisites such as the working directory, installed dependencies, required services, authentication, and permissions.
1. Ask for recovery options that don't repeat the failed action.
1. If debug logging was active for the session, use /troubleshoot to analyze the captured logs when you need to understand ignored instructions, unexpected tool behavior, or slow responses.
1. For deeper inspection, use the Agent Debug Log panel (Preview) to review model requests, tool calls, prompt-file discovery, and errors.

For connectivity, extension, customization, and MCP server problems, follow the [AI troubleshooting procedures](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md). To inspect an agent interaction, see [Debug chat interactions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md).

## Prevent the agent from drifting

Reduce the need for recovery by making the intended outcome observable:

* Define the task boundary, constraints, and files or systems that must not change.
* Include acceptance criteria, expected output, or test commands.
* Ask for a plan before implementation when the task spans several components or contains significant risk.
* Commit a known-good starting point with Git before a large change.
* Keep Manual permissions selected for unfamiliar repositories, tools, and workflows.
* Review the first meaningful result instead of waiting until the entire task is complete.
* Start a new session when you switch to an unrelated task.

## Related resources

* [Use chat in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md)
* [Review and revert agent changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md)
* [Troubleshoot AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md)
