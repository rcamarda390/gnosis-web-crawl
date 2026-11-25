---
title: "Proxy Server: Core"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Core."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-3.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Core.

## Core

| Option | Default | Description |
|--------|---------|-------------|
| --host | 127.0.0.1 | Host to bind to |
| --port | 8787 | Port to bind to |
| --uds | None | Serve on a Unix domain socket at this path instead of --host/--port. POSIX only — Windows has no AF_UNIX support in Python or asyncio. See Serving on a Unix socket |
| --workers | 1 | Number of Uvicorn worker processes |
| --limit-concurrency | 1000 | Maximum concurrent connections before Uvicorn returns 503 |
| --max-connections | 500 | Maximum upstream HTTP connections |
| --max-keepalive | 100 | Maximum upstream keep-alive connections |
| --http-proxy | None | HTTP proxy URL for upstream provider requests only; HTTPS provider APIs use CONNECT |
| --mode | cache | Optimization mode: token prioritizes compression, cache preserves provider prefix-cache stability. Default is cache (see Savings profiles) |
| --no-optimize | false | Disable optimization (passthrough mode) |
| --no-cache | false | Disable semantic caching |
| --no-rate-limit | false | Disable rate limiting |
| --log-file | None | Path to JSONL log file |
| --log-messages | false | Store full request/response content for the live feed |
| --budget | None | Daily budget limit in USD |
| --openai-api-url | https://api.openai.com | Custom OpenAI API URL |
| --provider-name | Detected from --openai-api-url | Display name for the OpenAI-compatible upstream on the dashboard (e.g. OpenRouter). Well-known hosts (OpenRouter, Groq, Together, Azure OpenAI, …) are detected automatically; this overrides them. Routing and pricing are unaffected. |
| --anthropic-api-url | Anthropic default | Custom Anthropic API URL |
| --gemini-api-url | Gemini default | Custom Gemini API URL |
| --backend | anthropic | Backend: anthropic, bedrock, openrouter, anyllm, or litellm-<provider> |

## Core (cont. 1)

| Option | Default | Description |
|--------|---------|-------------|
| --bedrock-api-url | None | Bedrock InvokeModel upstream for the /model/{id}/invoke passthrough routes (see Bedrock via a local gateway) |
| --factory-api-url | None | Factory Droid upstream (env: FACTORY_TARGET_API_URL). Registers /api/* routes: /api/llm/a/v1/messages is compressed, other /api/* paths pass through verbatim. Paths outside /api/ are never sent to Factory. Set automatically by headroom wrap droid (see [Factory Droid](https://github.com/docs/droid)) |
| --telemetry | false | Enable local, in-process usage stats (for your own /stats and dashboard; nothing leaves the machine) |
| --no-telemetry | false | Force local telemetry off (already the default) |
| --stateless | false | Disable filesystem writes and keep runtime state in memory |

Use --http-proxy or HEADROOM_HTTP_PROXY when only provider API traffic should go through a proxy:

```bash
headroom proxy --http-proxy http://proxy.internal:8080
```

Avoid setting process-wide variables such as HTTP_PROXY, HTTPS_PROXY, ALL_PROXY, or NO_PROXY for this use case. HTTPX reads those variables too, but Headroom also inherits them into tool executions, so they can proxy unrelated tool traffic.
