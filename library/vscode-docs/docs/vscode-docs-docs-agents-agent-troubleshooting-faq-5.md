---
title: "GitHub Copilot frequently asked questions: Why can't I see a Copilot session I already started?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use GitHub Copilot frequently asked questions: Why can't I see a Copilot session I already started?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq-4.md
---

# GitHub Copilot frequently asked questions

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitHub Copilot frequently asked questions: Why can't I see a Copilot session I already started?.

## Why can't I see a Copilot session I already started?

Check the workspace, host, state filters, and [External filter](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md). None hides external sessions; Last 7 Days is the default. Recent shows up to two recently updated external sessions and, at startup, hides those older than the second-most-recently updated local session. Copilot only discovers supported local sessions updated within the last seven days, so Last 30 Days doesn't extend its discovery period.

## Can I continue a VS Code Copilot session in the terminal?

Yes, open a Copilot session's context menu and select Resume in Terminal to continue it with GitHub Copilot CLI. Learn about [using Copilot CLI in the integrated terminal](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Does switching between the Chat view and Agents window start a new session?

No. When a session supports both interfaces, opening it in either one keeps the same conversation, harness, workspace, and worktree. [Switching surfaces](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md) does not create, fork, or hand off a session.

## Is picking up a session the same as syncing its history?

No, [local session discovery](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) lets you continue supported sessions from another application on your machine, while [history sync](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md) makes recorded session data available through your GitHub account. Sync is subject to your settings and organization policies and does not by itself provide control over a running agent. For live access from another device, use [GitHub environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) feature(github-environments) or [SSH or dev tunnels](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md). The session's host must remain running and reachable.

## Troubleshooting and feedback

### How can I provide feedback on Copilot?

Use the feedback action associated with an inline suggestion or next edit suggestion. For chat and agent issues, use the VS Code Issue Reporter.

See [Report an unresolved issue](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md) for the reporting steps, evidence checklist, and precautions for sharing diagnostic data. Follow the [Copilot issue-reporting guidelines](https://github.com/microsoft/vscode/wiki/Copilot-Issues) to make the report actionable.

## Additional resources

* [GitHub Copilot Trust Center](https://resources.github.com/copilot-trust-center/)
* [Security considerations for AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)
* [GitHub Copilot FAQ](https://github.com/features/copilot#faq) in the GitHub documentation
