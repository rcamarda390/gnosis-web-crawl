---
title: "Develop with AI: Markdown versions of documentation pages"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/develop-with-ai.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Develop with AI: Markdown versions of documentation pages."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-develop-with-ai.md
---

# Develop with AI

> Source: https://tailscale.com/docs/develop-with-ai.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Develop with AI: Markdown versions of documentation pages.

## Markdown versions of documentation pages

Every documentation topic is also published as Markdown, which you can paste into any chat assistant as context for a question. Two page actions appear below the title of each topic:

* Copy as Markdown copies the Markdown source of the topic to your clipboard.
* View as Markdown opens the Markdown source in a new tab.

You can also add .md to the end of any documentation URL to get the same Markdown. For example, https://tailscale.com/docs/features/exit-nodes.md returns the Markdown source of the exit nodes topic.

Pasting a topic into a chat gives the model the current text of that page, which is useful when you need an answer grounded in one specific procedure. For work that spans several topics, install the [Tailscale skill][docs-tailscale-skill] instead.

[docs-tailnet]: /docs/concepts/tailnet

[docs-tailscale-skill]: /docs/features/tailscale-skill

[xt-claude-code-mcp]: https://code.claude.com/docs/en/mcp

[xt-claude-connectors]: https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp

[xt-codex-mcp]: https://learn.chatgpt.com/docs/extend/mcp

[xt-cursor-mcp]: https://cursor.com/docs/mcp

[xt-mcp]: https://modelcontextprotocol.io/docs/getting-started/intro

[xt-vscode-mcp]: https://code.visualstudio.com/docs/agent-customization/mcp-servers
