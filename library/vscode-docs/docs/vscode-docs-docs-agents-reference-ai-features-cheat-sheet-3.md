---
title: "AI features cheat sheet: Get better results"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI features cheat sheet: Get better results."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-features-cheat-sheet.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-features-cheat-sheet-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-features-cheat-sheet-4.md
---

# AI features cheat sheet

> Source: https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI features cheat sheet: Get better results.

## Get better results

Combine the task, constraints, and verification in one request:

```prompt
Find the cause of the failing authentication test.
Fix the implementation without changing the expected behavior.
Run the relevant tests and summarize the change and results.
```

| I need to... | Action |
|---|---|
| Ground a request in my code | Select Add Context or type # to [attach files, symbols, or other context](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md). Include relevant errors and test output. |
| Balance quality, speed, and cost | Use the [model picker](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) to select an available option. Follow the [model selection guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model.md) to choose between Fusion, Auto, and individual models. Changing the model doesn't change the harness. |
| Compare models on the same task | For a new session in the Agents window, open the model picker and select [Compare Models](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models.md). Run the same prompt across multiple models and review their results side by side. Multiple attempts add model usage. |
| Use another agent provider | Open Session Target and [choose a harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). Check its account and tool requirements. |
| Use my own model credentials | Follow [BYOK setup](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) for Copilot sessions. feature(agent-host-byok-models) Inline suggestions and semantic search still require the GitHub Copilot service. |
| Reuse knowledge across conversations | Ask the agent to remember a durable convention with [Copilot Memory](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md). [Review and delete cloud memories](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md) on GitHub. |

## Get better results (cont. 1)

Agents can search your workspace and choose tools automatically. See [workspace context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md) for what they can find, and [AI credit usage guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md) to manage conversation cost.

To search yourself without exact keywords, use [semantic code search](by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions.md) (Preview) or [AI settings search](by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions.md).

<a name="customize-your-chat-experience"></a>

## Tailor agents to your project

Run Chat: Open Customizations to open the [Agent Customizations editor](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) for your selected session. Start with a recurring need, rather than configuring every option.

| I want to... | Use |
|---|---|
| Apply project conventions | [Instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) for coding standards and test commands. |
| Reuse a task or multi-step workflow | [Agent skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md), loaded when relevant or invoked by name. |
| Define a specialized role | [Custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) with focused instructions and tools. |
| Connect an external service | [Copilot connectors](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) feature(copilot-connectors) for supported services without server setup, or [MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) you configure yourself. |
| Use extension-provided tools | Follow [extension tool setup](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) to install and enable an extension in the editor or Agents window, then check its tools in Customizations > Tools. Extension management in the Agents window is Experimental. |
| Run commands at workflow events | [Hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) supported by your harness. |
| Install a packaged setup | [Agent plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) from [community or organization marketplaces](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). |
