---
title: "Move from the Local to the Copilot harness: Where do I choose which tools the agent can use?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Move from the Local to the Copilot harness: Where do I choose which tools the agent can use?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-8.md
---

# Move from the Local to the Copilot harness

> Source: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Move from the Local to the Copilot harness: Where do I choose which tools the agent can use?.

## Where do I choose which tools the agent can use?

With the Copilot harness selected, run Chat: Open Customizations and select Tools. Expand a tool group to select or clear individual tools. Your client-tool selection persists in the active user profile, rather than applying to only one request as in the Local harness feature(local-harness) picker.

The Copilot group lists the runtime's built-in tools, which aren't individually configurable in that list. Client-provided tools need the contributing client connected. Enabling a tool doesn't approve its use automatically. See [manage available tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

## What happens to my existing memory?

The Local harness's feature(local-harness) memory files and Copilot Memory are separate systems. Switching harnesses doesn't convert the existing files. By default, Copilot harness sessions use [cloud-backed Copilot Memory](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md), subject to your account settings and organization policies.

An [Experimental repository-local storage option](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md) is also available for Copilot harness sessions on your machine. It uses a different file from Local harness feature(local-harness) memory and doesn't support user-scoped memories. GitHub's cloud-memory settings and policies don't apply to that local store, so review its data-handling implications before turning it on.

Keep required team guidance in reviewed [instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) or [skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md), rather than relying on learned memories alone.

## Why can the same model behave differently after switching harnesses?

The model is one part of the agent. The harness determines the context and instructions it receives, which tools it can use, and how tool results and approvals feed back into the conversation. The same prompt and model can therefore produce different results in Local and Copilot harness sessions.

Compare the result on a task you know, including the edits, test results, and intervention needed to complete it. Don't assume that changing the harness preserves every tool or customization. See [what the harness choice changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md).

## Do I need to install Copilot CLI or the SDK?

No. VS Code includes the runtime needed for Copilot harness sessions. Sharing that runtime with Copilot CLI and the Copilot SDK doesn't require you to install either product separately. Follow the [account and setup requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) for the harness.

## Do I need to rebuild all my customizations?

No. Review the customizations that depend on Local harness feature(local-harness)-specific locations, formats, or tools. For example, prompt files need conversion to skills, personal agents and instructions in editor profile storage need to move, and hooks need manual review. Other customizations might already use supported locations and formats.

Start with the [migration list](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) rather than rewriting everything. Plugins and marketplaces are managed separately, but their tools and hooks still need a compatibility check. Supported formats can help you reuse customizations across clients; they don't guarantee identical tools or automatic synchronization of personal files.
