---
title: "Diagnose prompt caching with the Cache Explorer: Keep request context stable"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/cache-explorer.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Diagnose prompt caching with the Cache Explorer: Keep request context stable."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-cache-explorer.md
---

# Diagnose prompt caching with the Cache Explorer

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/cache-explorer.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Diagnose prompt caching with the Cache Explorer: Keep request context stable.

## Keep request context stable

The following practices can reduce unnecessary changes between turns:

* Choose session options before starting: Select the model, reasoning effort, context size, and required tools before the first request when possible.
* Keep shared instructions stable: Avoid editing instructions files or custom agent definitions while comparing turns. For guidance, see the [context engineering guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide.md).
* Attach only relevant context: Repeatedly adding or replacing attachments changes the request. Prefer focused context that the task needs.
* Isolate independent research: Use a [subagent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md) for a separate research task when keeping that exploration out of the parent conversation improves clarity.
* Reset long conversations intentionally: Start a new session or use /compact when accumulated history no longer helps the task.

Some request components are assembled by VS Code, extensions, or the model provider and are not directly controllable. If the first divergence is outside your configuration, use the comparison as diagnostic evidence rather than attempting to rewrite your prompt around it.

## Related resources

* [Debug chat interactions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md)
* [Optimize your AI usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md)
* [Context engineering guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide.md)
