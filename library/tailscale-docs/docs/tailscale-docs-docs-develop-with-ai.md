---
title: "Develop with AI"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/develop-with-ai.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Develop with AI."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-develop-with-ai-2.md
---

# Develop with AI

> Source: https://tailscale.com/docs/develop-with-ai.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Develop with AI.

Last validated Jul 28, 2026

Large language models are trained on a snapshot of public text, so they answer Tailscale questions from whatever documentation, forum posts, and blog articles were included in their training data. That material ages, and Tailscale configuration syntax changes. Tailscale provides four ways to give a model current information instead: a skill for coding agents, an MCP server that searches the documentation, an assistant built into this documentation site, and a Markdown version of every documentation page.

## Tailscale skill for coding agents

The Tailscale skill supplies coding agents with Tailscale reference material so they can configure your [tailnet][docs-tailnet] and build applications that use Tailscale. You install it once, and the agent draws on it when a request involves Tailscale. It follows the Agent Skills standard, so it works with Claude Code, Cursor, OpenCode, OpenAI Codex, Pi, and other agents that support the standard. For installation instructions and the full list of supported agents, refer to [Tailscale skill for coding agents][docs-tailscale-skill].

## MCP server for the documentation

Tailscale publishes a remote [Model Context Protocol][xt-mcp] (MCP) server at https://tailscale.mcp.kapa.ai/. Add it as a custom connector or a remote MCP server in a chat assistant or a coding agent, and the model gains a tool that searches the Tailscale documentation and returns the passages that match a question, along with the source URL for each passage.

Clients with a graphical interface accept the URL directly in their connector settings. Clients that read a JSON configuration file take an entry like this one:

```json
{
  "mcpServers": {
    "tailscale-docs": {
      "type": "http",
      "url": "https://tailscale.mcp.kapa.ai/"
    }
  }
}
```

The exact syntax and file location vary by client, and some clients use a different configuration format. Refer to the documentation for the client you use:

* [Claude Code][xt-claude-code-mcp]
* [Claude Desktop][xt-claude-connectors], which calls them custom connectors
* [Cursor][xt-cursor-mcp]
* [OpenAI Codex][xt-codex-mcp]
* [Visual Studio Code][xt-vscode-mcp]

Any other client that supports remote MCP servers connects the same way. For the general model, refer to the [Model Context Protocol documentation][xt-mcp].

The first time you connect, your client opens a browser window to authorize access. Complete the prompt, and the connection persists for that client.

The MCP server and the Tailscale skill cover different needs, so you can install both. The skill gives an agent packaged Tailscale guidance that it carries into every request. The MCP server lets the agent search current published documentation on demand, which helps when a question falls outside what the skill covers or when the agent needs the text of one specific topic.

## Ask AI

Every page on this documentation site includes an Ask AI assistant that answers questions in natural language using the Tailscale documentation and the Get started video playlist. Use it when you want an answer to a specific question without leaving the page you are reading, and to find which topic covers what you need.

Answers cite the topics they draw from. Follow the citations when you need the full procedure or the exact syntax.
