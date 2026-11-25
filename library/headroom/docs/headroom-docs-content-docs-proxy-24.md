---
title: "Proxy Server: Agent wrapping"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Agent wrapping."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-23.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-25.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Agent wrapping.

## Agent wrapping

Use headroom wrap to launch supported CLI agents through the local proxy:

```bash
# Claude Code
headroom wrap claude

# Claude Code extension in VS Code (configures settings, then starts the proxy)
headroom wrap vscode-claude

# OpenAI Codex
headroom wrap codex

# Aider
headroom wrap aider

# Cursor (starts the proxy and prints settings to paste into Cursor)
headroom wrap cursor

# Grok Build (updates ~/.grok/config.toml and starts the proxy)
headroom wrap grok-build
```

Wrapping can reuse an existing proxy instead of starting a new process. Its
startup-only settings do not change when you export different values in the
calling shell. wrap warns when an explicit HEADROOM_MODE,
HEADROOM_MIN_TOKENS, or HEADROOM_EXCLUDE_TOOLS disagrees with the settings
reported by that proxy. It does not restart a shared proxy or interrupt other
clients. Restart the proxy with the desired settings, or use --port to start
a separate instance. Tool exclusions are compared case-insensitively using the
effective router exclusions, including built-ins and tools protected by
HEADROOM_PROTECT_TOOL_RESULTS. Older proxies that do not report a setting
cannot be compared for that setting.

headroom wrap codex keeps routing scoped to the Codex process it launches: it
passes the proxy URL as a --config override and never writes it to
~/.codex/config.toml. Codex runs any session started with command-line
overrides in embedded mode, so a wrapped session does not use Codex's shared
background server and Codex prints "Running without the shared background
server". If you want the shared server, write the proxy routing to Codex's own
config instead, then start codex directly:

```bash
headroom init codex     # this project's .codex/config.toml (trusted projects)
headroom init -g codex  # ~/.codex/config.toml, for every project
```

## Agent wrapping (cont. 1)

That routing is persistent: it applies to every Codex session in that scope
until you remove it. headroom unwrap codex removes the -g routing; for a
project, delete the # --- Headroom init provider --- block from
.codex/config.toml. Unwrap removes only the routing: the Headroom
SessionStart hook that init adds to Codex's hooks.json stays, and still
starts a proxy when a Codex session begins until you delete it. On Windows,
nothing starts the proxy for this routing, so Codex cannot connect while the
proxy is down; use headroom install apply if you need a supervised proxy.

Cursor reads model endpoints from its settings UI, so headroom wrap cursor
does not rewrite Cursor configuration or launch the app. After it starts the
proxy, copy the printed base URL into Cursor's model settings.

Grok Build reads model endpoints from ~/.grok/config.toml. headroom wrap grok-build
injects or updates [model.grok-build] base_url to point at the local proxy, then
run grok from the same project directory. See [Grok Build Integration](https://github.com/docs/grok-build).

The official Claude Code extension reads Claude Code's user settings rather than
the terminal environment. Use headroom wrap vscode-claude, reload VS Code after
the first run, and keep the wrapper running. See the
[VS Code Claude Code guide](https://github.com/docs/vscode-claude-code) for verification and undo
steps.

For environment-driven clients, you can also set the base URL manually:

```bash
# Claude Code
ANTHROPIC_BASE_URL=http://localhost:8787 claude

# Any OpenAI-compatible CLI client that reads OPENAI_BASE_URL
OPENAI_BASE_URL=http://localhost:8787/v1 your-client
```

## Cloud providers

```bash
# AWS Bedrock
headroom proxy --backend bedrock --region us-east-1

# Google Vertex AI
headroom proxy --backend vertex_ai --region us-central1

# Azure OpenAI
headroom proxy --backend azure

# OpenRouter (400+ models)
OPENROUTER_API_KEY=sk-or-... headroom proxy --backend openrouter
```
