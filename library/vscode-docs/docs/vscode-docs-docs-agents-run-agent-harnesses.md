---
title: "Choose an agent harness"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Choose an agent harness."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses-2.md
---

# Choose an agent harness

> Source: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Choose an agent harness.

VS Code supports multiple agent harnesses, each with its own tools, customizations, and workflows. An agent harness coordinates the language model, context, and tools that an agent uses to complete your task.

Use this guide to compare the available options, identify which harness your session uses, select a harness or the Cloud execution target, and review its setup requirements.

For a deeper explanation of how harnesses work and differ from models and hosts, [learn about agent harness concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md).

> [!IMPORTANT]
> The Local harness is deprecated and will be removed by February 2027. Move your workflows to the Copilot harness before then. Follow [Move from the Local to the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md) to review customization compatibility, continue existing conversations, and verify organization controls.

<a name="choose-a-session-target"></a>

## Compare agent harnesses

Start with the Copilot harness for day-to-day coding and agent tasks. Choose another harness or the Cloud target when you need different tools, customizations, or execution workflows.

## Compare agent harnesses (cont. 1)

| Harness | What runs | What this means for your work |
|----------------|-----------|-------------------------------|
| Copilot | Run tasks using the Copilot SDK, which provides the shared agent experience across GitHub Copilot products. The agent works in the [Agent Host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md). | Sessions run independently of the editor window and can continue in the background after you close it, while the Agent Host stays running. You can also continue sessions across supported interfaces. See Copilot requirements and limitations. |
| Local feature(local-harness) | Run tasks within VS Code's built-in agent harness. The agent works in VS Code's [extension host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md). | Available only while you migrate to the Copilot harness, until removal in February 2027. The session is tied to the editor window: closing that window stops the agent's ongoing work. See Local requirements. |
| Claude | The Anthropic Claude Agent SDK is integrated into VS Code. | Sessions use Claude project configuration and provider workflows in your current workspace or an isolated worktree. See Claude requirements. |
| Codex | OpenAI Codex runs through the OpenAI Codex extension or the experimental Agent Host integration. | Sessions support interactive or background coding. Available interfaces depend on the integration. See Codex requirements. |
| Cloud | The Copilot harness runs in a managed cloud environment. Cloud is an execution target, not a separate harness. | Use an interactive [cloud session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions) and reconnect to continue work without keeping your own machine online. Cloud work uses a separate workspace rather than your local editor state. See Cloud target requirements. |
