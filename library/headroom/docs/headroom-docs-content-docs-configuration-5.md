---
title: "Configuration: Proxy Configuration"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Configuration: Proxy Configuration."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-4.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-6.md
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Configuration: Proxy Configuration.

## Proxy Configuration

### Command Line Options

```bash
headroom proxy \
  --port 8787 \              # Port to listen on
  --host 127.0.0.1 \         # Host to bind to
  --mode cache \             # default; freezes prior turns for prefix-cache stability
  --budget 10.00 \           # Daily budget limit in USD
  --log-file headroom.jsonl  # Log file path
```

### Feature Flags

```bash
# Disable optimization (passthrough mode)
headroom proxy --no-optimize

# Disable semantic caching
headroom proxy --no-cache

# Preserve provider prefix-cache stability instead of maximizing token removal
headroom proxy --mode cache

# Enable memory and live learning
headroom proxy --memory
headroom proxy --learn --min-evidence 3
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| HEADROOM_HOST | Proxy bind host | 127.0.0.1 |
| HEADROOM_PORT | Proxy bind port | 8787 |
| HEADROOM_MODE | Proxy optimization mode: token or cache | cache |
| HEADROOM_WORKERS | Uvicorn worker count | 1 |
| HEADROOM_LIMIT_CONCURRENCY | Maximum concurrent connections before 503 | 1000 |
| HEADROOM_MAX_CONNECTIONS | Maximum upstream HTTP connections | 500 |
| HEADROOM_MAX_KEEPALIVE | Maximum upstream keep-alive connections | 100 |
| HEADROOM_KEEPALIVE_EXPIRY | Seconds an idle upstream keep-alive connection is kept open | 90 |
| HEADROOM_HTTP_PROXY | HTTP proxy URL for upstream provider requests only; HTTPS provider APIs use CONNECT | -- |
| HEADROOM_BUDGET | Daily budget limit in USD | -- |
| HEADROOM_TELEMETRY | Set to on for local-only usage stats (powers your own /stats and dashboard; nothing is sent externally) | off |
| HEADROOM_STATELESS | Set to true to disable filesystem writes | false |
| HEADROOM_MODEL_LIMITS | Custom model config (JSON string or file path) | -- |
| HEADROOM_LOSSLESS_COMPACTION | Set to 0 to disable the byte-reversible lossless folds (grep heading, log run-collapse, diff/config folds) while leaving the rest of the compression pipeline active. Read per request, so the proxy's /admin/runtime-env hot-sync applies without a restart. | 1 |
| HEADROOM_BASE_URL | Base URL of the Headroom proxy (TypeScript SDK) | http://localhost:8787 |
| HEADROOM_API_KEY | Optional API key for authenticated Headroom endpoints (TypeScript SDK) | -- |
| HEADROOM_CONFIG_DIR | Canonical config (read-mostly) root. Derives models.json and per-plugin config paths when set. | ~/.headroom/config |
| HEADROOM_WORKSPACE_DIR | Canonical workspace (read-write state) root. Derives savings, memory DB, logs, TOIN, subscription state, and more when set. | ~/.headroom |
| HEADROOM_SAVINGS_PATH | Override persistent savings file location. Always wins when set. | derived from ${HEADROOM_WORKSPACE_DIR} |
