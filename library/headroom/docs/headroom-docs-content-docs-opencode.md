---
title: "OpenCode Integration"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use OpenCode Integration."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode-2.md
---

# OpenCode Integration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use OpenCode Integration.

Use headroom wrap opencode to route OpenCode LLM traffic through the Headroom proxy with a single command. The wrapper starts or reuses the proxy, writes OpenCode config, injects Headroom MCP tools, and launches OpenCode with the generated config.

The headroom-opencode npm package also exports a native OpenCode plugin. The plugin can be used directly from OpenCode config when you want in-process transport interception plus the Headroom retrieve tool.

## Quick Start

```bash
headroom wrap opencode
```

When you are done:

```bash
headroom unwrap opencode
```

## What wrap opencode Does

| Step | What happens |
|---|---|
| Proxy | Starts the Headroom proxy unless --no-proxy is set |
| Provider injection | Writes a headroom provider using @ai-sdk/openai-compatible into opencode.json, pointing at http://127.0.0.1:<port>/v1 |
| Runtime env | Sets OPENCODE_CONFIG_CONTENT with provider, plugin, and optional local MCP config so OpenCode picks up Headroom at launch |
| Provider compatibility | Leaves OPENAI_BASE_URL and ANTHROPIC_BASE_URL untouched so OpenCode /connect providers keep their own routing |
| MCP setup | Registers the Headroom MCP server (headroom_compress, headroom_retrieve, headroom_stats) |
| Serena MCP | Off by default; --code-memory serena registers Serena code navigation tools |
| Backup | Snapshots opencode.json to opencode.json.headroom-backup before making any changes |
| Launch | Starts the opencode binary through the proxy |

## Options

```bash
headroom wrap opencode \
  --port 8787 \
  --no-mcp \
  --code-memory serena \
  --code-graph \
  --no-proxy \
  --openai-api-url https://api.deepseek.com/v1 \
  --extra-model "deepseek-chat=DeepSeek Chat=65536" \
  --learn \
  --memory \
  --backend anthropic \
  --anyllm-provider ... \
  --region ... \
  -- <opencode args>
```

Pass --openai-api-url when OpenCode should route through a third-party
OpenAI-compatible provider instead of OpenAI itself — DeepSeek, Together,
OpenRouter, or a self-hosted gateway. Without it, OpenAI-compatible traffic is
forwarded to the default upstream (https://api.openai.com/v1), so a
non-OpenAI key is rejected with 401 Incorrect API key provided. Setting
OPENAI_TARGET_API_URL before wrapping has the same effect. See
[OpenCode + DeepSeek](https://github.com/docs/opencode-deepseek) for a full walkthrough.

The flag means the same thing whether or not wrap starts the proxy:

```bash
# wrap starts the proxy and points it at DeepSeek
headroom wrap opencode --openai-api-url https://api.deepseek.com/v1

# reuse a proxy you started yourself — it must already target that upstream
headroom proxy --port 8787 --openai-api-url https://api.deepseek.com/v1
headroom wrap opencode --no-proxy --openai-api-url https://api.deepseek.com/v1
```

With --no-proxy, wrap never starts or re-points a proxy. It checks the one
listening on --port and exits with an error — before it rewrites
opencode.json — if nothing is listening, the listener is not a Headroom
proxy, or it forwards OpenAI-compatible traffic to a different upstream. Start
the proxy with the upstream you want, or drop --no-proxy and let wrap start
it.

## Provider Model Mapping

The generated headroom provider exposes these models through the proxy:

| Provider model | Upstream model |
|---|---|
| headroom/claude-sonnet-4-6 | Claude Sonnet 4.6, 200K context, 16K output |
| headroom/claude-opus-4-6 | Claude Opus 4.6, 200K context, 16K output |
| headroom/claude-haiku-4-5-20251001 | Claude Haiku 4.5, 200K context, 8K output |
| headroom/gpt-4o | GPT-4o, 128K context, 16K output |
| headroom/gpt-4.1 | GPT-4.1, 1M context, 32K output |

The default model is headroom/claude-sonnet-4-6. Change it in opencode.json or in the generated OPENCODE_CONFIG_CONTENT payload.
