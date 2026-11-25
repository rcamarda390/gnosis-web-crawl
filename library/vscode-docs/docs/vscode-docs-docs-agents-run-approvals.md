---
title: "Manage approvals and permissions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/approvals.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage approvals and permissions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals-2.md
---

# Manage approvals and permissions

> Source: https://code.visualstudio.com/docs/agents/run/approvals.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage approvals and permissions.

In VS Code, agent permissions control which actions an agent can take without asking you, such as editing files or running terminal commands. When a prompt appears, you can approve or decline the requested action. Depending on the harness, you can also save an approval for matching requests in the current session or across sessions.

## How approvals work

Approving a command lets it run but doesn't expand its access. Sandboxing limits which files and network destinations the command can access, even after you approve it.

The available controls depend on the [agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) selected for your session, not the model. For example, a Copilot session that uses a Claude model still follows Copilot approval rules.

* Copilot approvals: choose a permission level, configure terminal command rules, or withdraw a saved approval.
* Claude permission modes: choose when to review edits and other tool calls.
* Codex approval presets: choose what the agent can access and who reviews approval requests.
* Local harness (deprecated): check compatibility differences for existing Local workflows.

Your organization can restrict which harnesses and permission levels are available. For example, when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), Claude and Codex aren't available unless your administrator permits them.

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Trust and safety concepts">
Learn how approvals and sandboxing protect your development environment.

* [Read about trust and safety](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md)

</div>

## Copilot approvals

A tool approval gives Copilot permission to take a specific action, such as running a terminal command. When Copilot asks, you can approve or decline that action without changing the session's permission level.

The permission level is a session-wide preset that determines when Copilot asks for your approval. With Manual permissions, you review actions that aren't already approved. Assisted permissions uses a model to decide which actions need your review. Allow all skips ordinary tool confirmations. None of these levels overrides organization policy or expands sandbox access.

## Tool approval

When a prompt appears, check the tool name, its inputs, and the command, path, or destination it will act on. Choose Allow Once if only this call should run, or Skip to decline it. If the command or its target is wrong, don't approve it. Tell the agent what to change.

Screenshot of a tool approval prompt in chat.

To approve similar calls without being asked each time, see Scope approvals in Copilot sessions.
