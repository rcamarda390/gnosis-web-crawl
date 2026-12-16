---
title: "Overview"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-overview-2.md
---

# Overview

> Source: https://docs.getbifrost.ai/cli-agents/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview.

> Use Bifrost with LibreChat, Claude Code, Codex CLI, Gemini CLI, Qwen Code, and more by pointing each tool at the correct Bifrost endpoint.

## Overview

Bifrost provides OpenAI-, Anthropic-, and Gemini-compatible endpoints for coding
agents. Point each agent at the URL shape it expects (see
Configuration below and the guide for your tool).

> [!TIP]
>
> Use [Bifrost CLI](by-subject/bifrost/quickstart/bifrost-quickstart-cli-getting-started.md) to configure gateway contexts,
> sign in, discover permitted models, and launch Claude Code, Codex CLI, Gemini
> CLI, or OpenCode without editing each harness's configuration manually.

That unlocks:

* Cross-provider model access: Use provider-qualified Bifrost models when the selected model supports the protocol and tool capabilities required by the agent
* MCP Tools Integration: All Model Context Protocol tools configured in Bifrost become available to your agents
* Built-in Observability: Monitor all agent interactions in real-time through Bifrost's logging dashboard
* Load Balancing: Automatically distribute requests across multiple providers and regions
* Advanced Features: Governance, caching, failover, and more - all transparent to your agent

> [!WARNING]
>
> Compatibility is not identical across every agent and model. Coding agents rely
> on tool calls, streaming, reasoning metadata, and provider-specific wire
> features. A model that works for chat can still be unsuitable for an agentic
> coding session. Review the harness-specific caveats before deployment.

> [!NOTE]
>
> If your Allowed Headers are already set to *, you can skip this note. If not and you face issues integrating Bifrost with your CLI agent, try switching to * or adding the specific headers required by your client. By default, Bifrost whitelists: Content-Type, Authorization, X-Requested-With, X-Stainless-Timeout, and X-Api-Key.

## CLI Agents

> [card] [LibreChat](by-subject/bifrost/cli-agents/bifrost-cli-agents-librechat.md)
>
> Open-source chat client supporting multiple providers

> [card] [Open WebUI](by-subject/bifrost/cli-agents/bifrost-cli-agents-open-webui.md)
>
> ChatGPT-like open-source chat interface

> [card] [Claude Code](by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md)
>
> AI-powered coding directly in your terminal

> [card] [Claude for Office](by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-for-office.md)
>
> Claude in Word, Excel, PowerPoint, and Outlook

> [card] [Claude Desktop](by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop.md)
>
> Route Claude Desktop App's Code tab through any provider

> [card] [GitHub Copilot](by-subject/bifrost/cli-agents/bifrost-cli-agents-github-copilot.md)
>
> Route the Copilot App, CLI, and VS Code extension through any provider

> [card] [Codex CLI](by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli.md)
>
> OpenAI's powerful code generation CLI

> [card] [Gemini CLI](by-subject/bifrost/cli-agents/bifrost-cli-agents-gemini-cli.md)
>
> Google's coding assistant with advanced reasoning

> [card] [Qwen Code](by-subject/bifrost/cli-agents/bifrost-cli-agents-qwen-code.md)
>
> Alibaba's coding assistant

> [card] [OpenCode](by-subject/bifrost/cli-agents/bifrost-cli-agents-opencode.md)
>
> Terminal-based coding assistant by SST

## Editors

> [card] [Cursor](by-subject/bifrost/cli-agents/bifrost-cli-agents-cursor.md)
>
> AI-powered IDE with MCP integration and virtual key support

> [card] [Zed Editor](by-subject/bifrost/cli-agents/bifrost-cli-agents-zed-editor.md)
>
> High-performance editor with AI integration

> [card] [Roo Code](by-subject/bifrost/cli-agents/bifrost-cli-agents-roo-code.md)
>
> AI-powered VS Code extension with multi-provider support
