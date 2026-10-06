---
title: "Proxy Server: `POST /v1/compress` (cont. 17)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Proxy Server: `POST /v1/compress` (cont. 17)."
relates_to: ["headroom-docs-content-docs-proxy", "headroom-docs-content-docs-proxy-19", "headroom-docs-content-docs-proxy-21"]
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Proxy Server: `POST /v1/compress` (cont. 17).

## `POST /v1/compress` (cont. 17)

**The contract is itself an extension.** Core exposes a compress-turn seam (`headroom.proxy.compress_turn`): an extension registers a contract with `register_compress_turn_extension`, and per request it may claim the body (`begin`), prepare executor-side work (`prepare`), rewrite the outbound messages at the one safe moment in session mode (`transform`, after the prefix replay and before the tracker records what was returned), add response fields and transform labels (`finish`), take ownership of the outcome (`commit`), and answer the fail-open cases (`fail_open_fields`). The gateway turn contract described above is installed through that seam by `headroom.proxy.gateway_extension` (on by default; `HEADROOM_GATEWAY_CONTRACT=0` leaves it out, after which a `gateway` block is ignored and the endpoint answers in legacy shape). A third-party contract's `install(app, config)` finds the `/v1/compress` exposure policy on `app.state.compress_route_dependencies` for any route it adds.

<Callout type="info" title="Not the same as HEADROOM_KOMPRESS_ENDPOINT">
`HEADROOM_KOMPRESS_ENDPOINT` points *outbound* at a remote Kompress ML model server that happens to expose a `/compress` path. It is unrelated to this inbound endpoint.
</Callout>

## Agent wrapping

Use `headroom wrap` to launch supported CLI agents through the local proxy:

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

`headroom wrap codex` keeps routing scoped to the Codex process it launches: it
passes the proxy URL as a `--config` override and never writes it to
`~/.codex/config.toml`. Codex runs any session started with command-line
overrides in embedded mode, so a wrapped session does not use Codex's shared
background server and Codex prints "Running without the shared background
server". If you want the shared server, write the proxy routing to Codex's own
config instead, then start `codex` directly:

```bash
headroom init codex     # this project's .codex/config.toml (trusted projects)
headroom init -g codex  # ~/.codex/config.toml, for every project
```

That routing is persistent: it applies to every Codex session in that scope
until you remove it.

Cursor reads model endpoints from its settings UI, so `headroom wrap cursor`
does not rewrite Cursor configuration or launch the app. After it starts the
proxy, copy the printed base URL into Cursor's model settings.

Grok Build reads model endpoints from `~/.grok/config.toml`. `headroom wrap grok-build`
injects or updates `[model.grok-build] base_url` to point at the local proxy, then
run `grok` from the same project directory. See [Grok Build Integration](/docs/grok-build).

## Agent wrapping (cont. 1)

The official Claude Code extension reads Claude Code's user settings rather than
the terminal environment. Use `headroom wrap vscode-claude`, reload VS Code after
the first run, and keep the wrapper running. See the
[VS Code Claude Code guide](/docs/vscode-claude-code) for verification and undo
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
