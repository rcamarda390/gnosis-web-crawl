---
title: "Optimize AI credit usage in VS Code: Inspect token usage and caching"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/optimize-usage.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Optimize AI credit usage in VS Code: Inspect token usage and caching."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage-3.md
---

# Optimize AI credit usage in VS Code

> Source: https://code.visualstudio.com/docs/agents/guides/optimize-usage.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Optimize AI credit usage in VS Code: Inspect token usage and caching.

## Inspect token usage and caching

Use the [Agent Debug Logs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md) to understand what is consuming credits in a session:

* The Summary view shows aggregate token usage for the session, including total tool calls and overall duration.
* The [Cache Explorer view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-cache-explorer.md) shows prompt cache hit rates and how many input tokens were reused. Prompt caching lets model providers reuse the prefix of a request that matches a previous one, which reduces latency and token costs.

Use these measurements as an optimization loop:

1. Run a representative task and record its quality, reliability, credits, tokens, duration, tool calls, and errors.
1. Change one variable, such as the model, available tools, delegation strategy, or grounding source.
1. Repeat the task and compare the results.
1. Keep the configuration that meets your quality threshold at the lowest cost.

## Related content

* [AI credits and model costs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md)
* [Choose and configure language models](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md)
* [Best practices for GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md)
* [GitHub Copilot plans](https://docs.github.com/en/copilot/get-started/plans)
* [Usage-based billing](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals)
