---
title: "Configure AI for your codebase"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure AI for your codebase."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide-2.md
---

# Configure AI for your codebase

> Source: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure AI for your codebase.

AI agents need reliable project context to follow your repository's structure and conventions. Build on the documentation and automation you already maintain. Start with one repeated problem, reuse an existing customization when it fits, and add your repository's own guidance only where needed.

This guide first helps you choose the right customization, then shows how the pieces fit together in a TypeScript API project. You'll apply what you need to your repository with focused project instructions and optional extensions. Finally, you'll try a representative task and refine the guidance based on the results.

The example uses the GitHub Copilot harness in Visual Studio Code, with alternatives for the Anthropic Claude and OpenAI Codex harnesses. A harness is the agent environment that provides tools and loads customizations. It is separate from the language model.

## Before you start

### Prepare your session

* Open your repository root.
* Complete the [setup and authentication for your harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) in VS Code.
* [Select your harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) from Session Target and use it throughout setup.

Choose the article's tabs for your harness, not your language model. For example, a Claude model in a Copilot session still uses the Copilot harness.

> [!NOTE]
> Work in the current folder rather than a new worktree so new sessions can access your uncommitted customization files. In the Agents window, leave New Worktree unselected.

> [!NOTE]
> Claude and Codex harnesses are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits them. Contact the IT team that deployed the settings to discuss access.

### Review your existing setup

Before adding another customization, check what the project already provides:

* Existing instruction files, skills, agents, and installed plugins for your harness.
* Setup, build, lint, and test commands documented in README.md, CONTRIBUTING.md, or other project documentation.
* Representative implementations, tests, and shared helpers that demonstrate the conventions you want followed.

Fix missing, stale, or unreliable documentation and commands that affect the task you want to improve. A customization should point to those shared sources rather than maintain a separate version solely for the agent.

If you haven't used an agent on this repository yet, run a representative task and use its result as a baseline. Otherwise, choose one recurring problem and note what the agent currently does and what a better result would look like. For example, generated API tests duplicate setup code, but should reuse the project's existing test helper.

## Choose the right customization

Choose the customization that matches the need. A one-time requirement belongs in the current prompt, not shared project configuration.

| What you encounter | Smallest useful response |
|------|-----|
| A published workflow already covers the capability you need | Reuse an existing skill or [plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) before building another |
| The agent puts handlers in the wrong layer or uses the wrong project command | Add project instructions pointing to the expected structure, examples, and commands |
| Generated tests repeatedly duplicate shared setup | Add scoped rules for the relevant test files |
| You repeatedly need an API investigation with the same scope and output | Define a custom agent for that role |
| You repeat the same procedure to prepare a change for review | Package the procedure as an agent skill |
| A command needs to run at a supported workflow event without the model requesting it | Configure a hook |
