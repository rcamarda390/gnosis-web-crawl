---
title: "Optimize AI credit usage in VS Code: Exclude files from chat context"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/optimize-usage.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Optimize AI credit usage in VS Code: Exclude files from chat context."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage-4.md
---

# Optimize AI credit usage in VS Code

> Source: https://code.visualstudio.com/docs/agents/guides/optimize-usage.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Optimize AI credit usage in VS Code: Exclude files from chat context.

## Exclude files from chat context

Large generated files, build outputs, or irrelevant directories can increase token usage without adding value. Exclude these files to keep agent context focused:

* Use a .gitignore file to exclude files from the [workspace index](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md) and from agent text search and grep.
* Use the setting(files.exclude) setting to hide files from VS Code entirely, which also excludes them from the index and agent search tools.
* Use the setting(search.exclude) setting to exclude files from agent text search and grep while keeping them visible in the Explorer, for example log files you want to open manually but not include in search results.

Search match snippets count toward the context window even when the agent doesn't open the matched file. Excluding noisy paths reduces irrelevant tokens in search results.

For more information and example configurations, see [improve agent search with exclusion settings](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md).

## Manage context with compaction

When a conversation grows long, use /compact to summarize older parts of the conversation and reclaim context window space. You can optionally add instructions to guide the summary, for example /compact focus on the API design decisions.

For more information, see [context compaction](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Monitor your usage

You can monitor your AI credit usage in VS Code for a specific chat request, the cumulative usage for a session, and your overall monthly consumption. This helps you understand which requests are more expensive, spot expensive conversations, and manage your usage over time.

To view the cost for a single request, hover over the chat response to see the credit consumption for that turn. This helps you understand which requests are more expensive and adjust your prompts or model selection accordingly.

To view the cumulative cost and token breakdown for the entire session, hover over or select the context window control in the chat input. The session info popover shows the total cost in credits and the cumulative context window token usage for the whole session, complementing the per-turn credit consumption already shown for individual requests.

Screenshot of VS Code Chat view, showing the context window usage control in the chat input box.

To view your overall monthly consumption, open the Copilot status dashboard from the VS Code Status Bar. The dashboard shows the percentage of your monthly allowance you have used for AI credits (and inline suggestions for the Copilot Free plan).

Screenshot of the Copilot status dashboard, showing the percentage of monthly AI credits used and a link to view usage details on GitHub.

Visit the GitHub Copilot documentation for more information about [monitoring usage and entitlements](https://docs.github.com/en/copilot/managing-copilot/monitoring-usage-and-entitlements/monitoring-your-copilot-usage-and-entitlements).

You can also run the /chronicle:cost-tips command in any chat session to get personalized recommendations for optimizing your AI credit usage based on your recent activity. Learn more about [session insights and the chronicle command](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md).
