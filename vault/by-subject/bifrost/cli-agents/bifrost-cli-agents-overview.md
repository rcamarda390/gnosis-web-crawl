---
title: "Overview"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview."
relates_to: ["bifrost-cli-agents-overview-2"]
---

# Overview

> Source: https://docs.getbifrost.ai/cli-agents/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview.

> Use Bifrost with LibreChat, Claude Code, Codex CLI, Gemini CLI, Qwen Code, and more by pointing each tool at the correct Bifrost endpoint.

## Overview

Bifrost provides **100% compatible endpoints** for OpenAI, Anthropic, and Gemini APIs, making it seamless to integrate with any agent that uses these providers. Point each agent at the Bifrost URL shape it expects (see [Configuration](#configuration) below and the guide for your tool). That unlocks:

* **Universal Model Access**: Use **any provider/model** configured in Bifrost with any agent (e.g., use GPT-5 with Claude Code, or Claude Sonnet 4.5 with Codex CLI)
* **MCP Tools Integration**: All Model Context Protocol tools configured in Bifrost become available to your agents
* **Built-in Observability**: Monitor all agent interactions in real-time through Bifrost's logging dashboard
* **Load Balancing**: Automatically distribute requests across multiple providers and regions
* **Advanced Features**: Governance, caching, failover, and more - all transparent to your agent

<Note>
  If your Allowed Headers are already set to `*`, you can skip this note. If not and you face issues integrating Bifrost with your CLI agent, try switching to `*` or adding the specific headers required by your client. By default, Bifrost whitelists: `Content-Type`, `Authorization`, `X-Requested-With`, `X-Stainless-Timeout`, and `X-Api-Key`.
</Note>

## CLI Agents

<CardGroup cols={3}>
  <Card title="LibreChat" icon="comments" href="/cli-agents/librechat">
    Open-source chat client supporting multiple providers
  </Card>

  <Card title="Open WebUI" icon="globe" href="/cli-agents/open-webui">
    ChatGPT-like open-source chat interface
  </Card>

  <Card title="Claude Code" icon="terminal" href="/cli-agents/claude-code">
    AI-powered coding directly in your terminal
  </Card>

  <Card title="Claude for Office" icon="file-word" href="/cli-agents/claude-for-office">
    Claude in Word, Excel, PowerPoint, and Outlook
  </Card>

  <Card title="Claude Desktop" icon="desktop" href="/cli-agents/claude-desktop">
    Route Claude Desktop App's Code tab through any provider
  </Card>

  <Card title="GitHub Copilot" icon="github" href="/cli-agents/github-copilot">
    Route the Copilot App, CLI, and VS Code extension through any provider
  </Card>

  <Card title="Codex CLI" icon="code" href="/cli-agents/codex-cli">
    OpenAI's powerful code generation CLI
  </Card>

  <Card title="Gemini CLI" icon="diamond" href="/cli-agents/gemini-cli">
    Google's coding assistant with advanced reasoning
  </Card>

  <Card title="Qwen Code" icon="q" href="/cli-agents/qwen-code">
    Alibaba's coding assistant
  </Card>

  <Card title="Opencode" icon="square-code" href="/cli-agents/opencode">
    Terminal-based coding assistant by SST
  </Card>
</CardGroup>

## Editors

<CardGroup cols={3}>
  <Card title="Cursor" icon="mouse-pointer" href="/cli-agents/cursor">
    AI-powered IDE with MCP integration and virtual key support
  </Card>

  <Card title="Zed Editor" icon="window" href="/cli-agents/zed-editor">
    High-performance editor with AI integration
  </Card>

  <Card title="Roo Code" icon="code" href="/cli-agents/roo-code">
    AI-powered VS Code extension with multi-provider support
  </Card>
</CardGroup>

## Configuration

<Note>
  **OpenAI-compatible URL shape** varies by client: tools such as **Codex CLI** need the API base to end with **`/v1`** (e.g. `https://your-gateway/openai/v1`). Official OpenAI SDKs often take `https://your-gateway/openai` and add `/v1` to request paths. Use the page for your agent to avoid 404s or wrong-host errors.
</Note>

Agent integrations work with your existing Bifrost configuration. Ensure you have:

* **Providers configured**: See [Provider Configuration](/quickstart/gateway/provider-configuration) for setup details
* **Optional: MCP tools**: See [MCP Integration](/mcp/overview) to enhance agent capabilities
