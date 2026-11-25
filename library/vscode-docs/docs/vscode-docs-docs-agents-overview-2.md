---
title: "Build with AI in VS Code: Choose how you work (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Build with AI in VS Code: Choose how you work (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview-3.md
---

# Build with AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Build with AI in VS Code: Choose how you work (cont. 1).

## Choose how you work (cont. 1)

For a focused edit, use [inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md) without leaving your code. To compare features for a specific task, use the [AI features cheat sheet](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-features-cheat-sheet.md).

## Choose your models, agents, and tools

For a first agent task, [use the quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md) without configuring every option. You can adapt the choices below as your needs change.

| Choice | Options |
|--------|---------|
| Models | Choose [models from multiple providers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) through GitHub Copilot, or use your own [API key (BYOK)](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) or a supported local model. For help deciding, [compare and choose models for your tasks](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model.md). |
| Agent harnesses | Choose between Copilot, Claude, or Codex based on its [tools and workflows](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). |
| Access and billing | Use your existing GitHub Copilot plan, a supported provider account, or an API key. Check [requirements for your harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). |
| Customization | Tailor agents with [plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md), [project instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md), and [skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md). Connect external tools through [Model Context Protocol (MCP) servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md). |

## Continue across interfaces and machines

Continuity means picking up agent work across supported interfaces and machines without starting over. Choose where you interact with an agent while its workspace and execution stay on the host. Session support and requirements differ by harness and destination.

| Where you want to work | Start here |
|------------------------|------------|
| Across Copilot apps and devices | Use [GitHub environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) feature(github-environments) to register your development machine and continue its agent sessions from VS Code, the GitHub Copilot app, Copilot CLI, GitHub.com, or GitHub Mobile. Available actions vary by client. |
| On managed cloud compute | Use [cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions) for interactive agent work without keeping your own machine online. Reopen the existing cloud session to continue the conversation. Execution stays in the cloud environment, whose availability and lifetime are managed by the service. |
| Editor or Agents window | Use the GitHub Copilot, Claude, or Codex agent harness in VS Code and [continue your session across interfaces](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md). |
| VS Code on another machine | Use VS Code-specific remote connections through [SSH](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) or a [dev tunnel](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md). Dev tunnels also support the [browser-based Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md). |

For sessions that run on your own machine, keep the host running and reachable. Cloud sessions use managed compute instead. Start a cloud session for work in the cloud, then reopen that session to continue.

## Continue across interfaces and machines (cont. 1)

Use your own private repository to [start a cloud agent task in VS Code and continue it in Copilot CLI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-cloud-continuity-tutorial.md) (Experimental).

Where tools run and where the model is hosted are separate choices. An agent can edit files on your machine while sending model requests to a hosted provider.
