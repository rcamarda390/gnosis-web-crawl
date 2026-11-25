---
title: "Use custom instructions in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/custom-instructions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use custom instructions in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions-2.md
---

# Use custom instructions in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/custom-instructions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use custom instructions in VS Code.

Custom instructions give an agent reusable guidance about your project, such as where to add code, which libraries to use, and which tests to run. Store this guidance in Markdown files instead of repeating it in every prompt, and share project instructions through source control.

Start with one convention the agent repeatedly misses. Create instructions in the [Agent Customizations editor](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md), then test their effect in a new chat before adding more targeted guidance. For supported locations, file syntax, and settings, see the [Custom instructions reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).

Instructions guide the model. They don't guarantee compliance or replace tests, code review, or security controls. They don't apply to [inline suggestions](by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions.md) as you type.

## Get started with project instructions

Open the repository root and [select the agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) you intend to use. The harness determines which instruction files it reads. Choosing a Claude model in a Copilot session, for example, doesn't switch to the Claude harness.

For this first setup, work in the current folder rather than a new worktree so the test session can access your uncommitted instructions.

## Create project instructions

1. Run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)) to open the Agent Customizations editor and select the Instructions tab.

1. To add a project instructions file, select + next to Workspace and choose the project instruction file offered for your harness, such as AGENTS.md or CLAUDE.md. The editor creates or opens the file in your workspace.

   If your repository already has a project instructions file, open it instead of creating a competing copy.

1. Add a few specific rules that address the repeated problem. For example, a Node.js API project might use the following instructions. Replace the paths and test command with ones that work in your repository.

   ```markdown
   # Project instructions

   * Add HTTP handlers under `src/api/routes`.
   * Keep database access in `src/repositories` so handlers remain independently testable.
   * Add or update tests for behavior changes, and run `npm test -- <test-file>` for the affected tests.
   ```

1. Save the file. No frontmatter is needed for these project instruction files.

#### Create the file directly

If you prefer to create the file outside the Agent Customizations editor, use a supported project instructions file for your harness. Paths below are relative to the repository root. Create missing folders as needed.

| Harness | Project instructions file |
|---------|---------------------------|
| Copilot | .github/copilot-instructions.md or AGENTS.md |
| Anthropic Claude | CLAUDE.md |
| OpenAI Codex | AGENTS.md |
| Local feature(local-harness) | .github/copilot-instructions.md or AGENTS.md |

Add your rules, save the file, and verify it as described below. AGENTS.md is a cross-agent format, not a Codex-only file. See [supported formats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md) before sharing one file across harnesses.
