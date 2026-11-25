---
title: "Move from the Local to the Copilot harness: Understand what changes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Move from the Local to the Copilot harness: Understand what changes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-3.md
---

# Move from the Local to the Copilot harness

> Source: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Move from the Local to the Copilot harness: Understand what changes.

## Understand what changes

Local feature(local-harness) and Copilot are harness choices in the Session Target picker. The Local harness feature(local-harness) is the legacy, editor-specific implementation. The Copilot harness uses the Copilot SDK, the shared runtime across GitHub Copilot products. Switching between them changes the software that coordinates the agent's work, not whether you use GitHub Copilot.

The harness is also separate from the model and where your code runs. Selecting a Claude model doesn't switch to the Claude harness, and selecting the Copilot harness doesn't move your files to the cloud. The [Agent Host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md) is the process that runs Copilot sessions. The editor's Chat view and the Agents window are interfaces for working with those sessions.

Use the Copilot harness for new workflows, but review compatibility before replacing an existing Local harness feature(local-harness) setup. Tools and customization support can differ, and personal settings don't automatically synchronize across clients. If an integration still requires the Local harness feature(local-harness), review the temporary fallback guidance with your administrator. For more background on these distinctions, see [agent harness concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md).

## Before you start

* Update to your organization's current approved VS Code release. Check feature-specific prerequisites and any [managed minimum-version requirement](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).
* Sign in with the GitHub account that has your approved Copilot access. Follow [Copilot setup](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) or the [GHE.com account guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) as applicable.
* Choose a small task that already works in the Local harnessfeature(local-harness). Record the expected result, required tools, customizations, and approvals so you can compare the workflow after the switch.
* Back up customization files and settings before changing them.

## Start a Copilot session

1. Open the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) in the editor, or open the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).
1. Select New Chat (+) in the Chat view, or New in the Agents window. Select your project when prompted.
1. Open Session Target and select Copilot.
1. Select an available model and agent for your task.

To use assisted permissions, open the permissions picker in the chat input and select Assisted permissions. See [permission levels](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) for the available options.

To check an existing session, [identify its current harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). Choosing a different model or opening the session in another interface doesn't change its harness.
