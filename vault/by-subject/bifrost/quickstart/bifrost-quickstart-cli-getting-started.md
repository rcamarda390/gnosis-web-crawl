---
title: "Bifrost CLI"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/cli/getting-started.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Bifrost CLI."
relates_to: ["bifrost-quickstart-cli-getting-started-2"]
---

# Bifrost CLI

> Source: https://docs.getbifrost.ai/quickstart/cli/getting-started.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Bifrost CLI.

> Launch any coding agent through Bifrost with a single command. Automatic configuration, model selection, and MCP integration - no environment variables needed.

## What is Bifrost CLI?

<Frame>
  <iframe src="https://drive.google.com/file/d/1Sh1-xCJrVeccKscaowznopHNdyoGl2zu/preview" title="Embedded content" className="w-full h-96 rounded-md" />
</Frame>

Bifrost CLI is an interactive terminal tool that connects your favorite coding agents - Claude Code, Codex CLI, Gemini CLI, and Opencode - to your Bifrost gateway with zero manual configuration.

Instead of setting environment variables, editing config files, and looking up provider paths, you just run `bifrost` and pick your agent, model, and go.

**What it does for you:**

* Automatically configures base URLs, API keys, and model settings for each agent
* Fetches available models from your Bifrost gateway's `/v1/models` endpoint
* Installs missing agents via npm if needed
* Auto-attaches Bifrost's MCP server to Claude Code for tool access
* Launches agents inside a persistent tabbed terminal UI so you can switch sessions without re-running the CLI
* Shows per-tab activity badges so you can tell when a session is progressing, idle, or has sent an alert
* Stores your selections securely (virtual keys go to your OS keyring, never plaintext on disk)

## Installation

```bash theme={null}
npx -y @maximhq/bifrost-cli
```

This downloads and runs the latest Bifrost CLI. No global install required - npx handles everything.

<Note>
  Bifrost CLI requires **Node.js 18+** (for npx) and a running Bifrost gateway. See [Gateway Setup](/quickstart/gateway/setting-up) if you haven't started one yet.
</Note>

### Install a Specific Version

```bash theme={null}
npx -y @maximhq/bifrost-cli --cli-version v1.0.0
```

## 1. Start your Bifrost gateway

Make sure your Bifrost gateway is running. The default is `http://localhost:8080`:

```bash theme={null}
npx -y @maximhq/bifrost
```

## 2. Launch the CLI

In another terminal:

To install

```bash theme={null}
npx -y @maximhq/bifrost-cli
```

If you have already installed run

```bash theme={null}
bifrost
```

<Frame>
  <img src="https://mintcdn.com/bifrost/1dT1Z8aDrptJAYPC/media/cli/welcome-screen.png?fit=max&auto=format&n=1dT1Z8aDrptJAYPC&q=85&s=3123cfe2d85956ad821fa6b69ce0b410" alt="CLI welcome screen" width="3520" height="2384" data-path="media/cli/welcome-screen.png" />
</Frame>
