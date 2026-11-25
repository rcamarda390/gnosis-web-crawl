---
title: "Agent tutorials and guides: Customize and coordinate agents"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent tutorials and guides: Customize and coordinate agents."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-overview.md
---

# Agent tutorials and guides

> Source: https://code.visualstudio.com/docs/agents/guides/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent tutorials and guides: Customize and coordinate agents.

## Customize and coordinate agents

* [Adapt agents to your project](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md): share project instructions, then add skills or custom agents where needed. Setup: your repository.

* [Set up a context engineering workflow](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide.md): connect project context, planning, and implementation with instructions, custom agents, and prompt files. Setup: your repository, Local harness feature(local-harness) in the Chat view.

* [Run independent tasks in parallel](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md): work in separate Git worktrees, review each result, then integrate and retest. Setup: your Git repository, Copilot in the Agents window. Complete one agent task first.

* [Continue a cloud session in your terminal](by-subject/vscode-docs/docs/vscode-docs-docs-agents-cloud-continuity-tutorial.md) feature(cloud-sessions): explore a repository in the cloud, then continue the same session in your terminal. Setup: your private repository, cloud session access, and Copilot CLI.

## Improve results and recover

* [Compare and choose models](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model.md): start with Fusion, Auto, or an individual model, then compare results when you need more evidence. Use your own repository with working tests.

* [Get an agent back on track](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md): choose whether to steer a request, recover unwanted changes, or reset conversation context.

* [Reduce AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md): compare model costs and results, focus context, and scope tools to reduce unnecessary usage.

* [Find prompt examples](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples.md): adapt prompts for exploring code, building features, debugging, and testing.

## Experienced-agent fast track

If you already use AI coding tools but are new to VS Code, bring your workflow to your own repository without completing the sample tutorials:

1. [Open your repository as a workspace](by-subject/vscode-docs/docs/vscode-docs-docs-getstarted-overview.md).

1. Connect your existing account by following the [setup for your agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md), or [connect a model with your own API key](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

1. Use the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) to work alongside your editor, tests, and debugger, or the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) to coordinate tasks across multiple projects.

Start with a bounded task: [explore the codebase](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md) or [add a feature](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature.md). Check the guide's harness and interface requirements, and [review and validate edits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) before you integrate them.

## Match a guide to your setup

* Project: check whether the guide uses a sample or your own repository, and which development tools it requires.
* Harness: use the specified harness. Tools and customization formats can differ, even with the same model.
* Interface: follow the steps in the specified Chat view or Agents window.

## Background and help

* [How agents work](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md): understand the agent loop and the role of models, context, and tools.

* [Best practices for using AI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md): scope tasks, provide relevant context, and verify results.

* [Troubleshoot AI features](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md): diagnose setup, sign-in, connection, and other technical issues.
