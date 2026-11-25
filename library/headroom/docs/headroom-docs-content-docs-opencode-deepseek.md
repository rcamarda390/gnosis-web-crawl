---
title: "OpenCode + DeepSeek"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode-deepseek.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use OpenCode + DeepSeek."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode-deepseek-2.md
---

# OpenCode + DeepSeek

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode-deepseek.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use OpenCode + DeepSeek.

Cut DeepSeek API costs with Headroom's context compression proxy: tool outputs,
logs, and search results are compressed before they reach the model, and
responses can be shaped to be more concise.

## How it works

```
OpenCode → Headroom Proxy (:8787) → DeepSeek API
              ↑ compresses input
              + shapes output
```

The proxy sits between OpenCode and DeepSeek. It compresses tool outputs, logs,
and search results before they reach the model, then shapes responses to be
concise. DeepSeek's API is OpenAI-compatible — one flag and you're running.

## 1. Install Headroom

```bash
pip install "headroom-ai[proxy]"
# or via uv:
uv tool install "headroom-ai[proxy]"
```

You get SmartCrusher (structural compression), the proxy, output shaping, and
the MCP server — everything you need.

## 2. Get your DeepSeek API key

Sign up at [platform.deepseek.com](https://platform.deepseek.com) and generate
an API key.

Store it somewhere safe:
```bash
export DEEPSEEK_API_KEY="sk-your-deepseek-key-here"
```

## 3. Start the proxy

```bash
headroom proxy \
  --port 8787 \
  --openai-api-url https://api.deepseek.com/v1
```

The proxy auto-detects api.deepseek.com and labels itself "DeepSeek" on the
dashboard. Verify it's running:

```bash
curl http://127.0.0.1:8787/health
# → "status": "healthy"
```

To see which models the proxy exposes:
```bash
curl -s http://127.0.0.1:8787/v1/models \
  -H "Authorization: Bearer sk-your-key" | jq '.data[].id'
```

### With output shaping (optional)

Output shaping makes the model's responses shorter — fewer tokens, lower cost:

```bash
HEADROOM_OUTPUT_SHAPER=1 HEADROOM_VERBOSITY_LEVEL=2 \
headroom proxy --port 8787 --openai-api-url https://api.deepseek.com/v1
```

Verbosity levels:

| Level | Behavior |
|---|---|
| 1 | Skip preambles/postambles |
| 2 | + Don't restate code/file content already in context (recommended) |
| 3 | + Omit rationale unless asked |
| 4 | Maximum — fragments, zero fluff |

## 4. Configure OpenCode

Note: If you have an existing ~/.config/opencode/opencode.json (for MCP
servers, etc.), merge the provider section into that file. Having both .json
and .jsonc in the same directory can cause conflicts.

Edit ~/.config/opencode/opencode.json:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "model": "headroom/deepseek-v4-pro",
  "provider": {
    "headroom": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "Headroom Proxy",
      "options": {
        "baseURL": "http://127.0.0.1:8787/v1",
        "apiKey": "sk-your-deepseek-key"
      },
      "models": {
        "deepseek-v4-pro": {
          "name": "DeepSeek V4 Pro",
          "limit": { "context": 1000000, "output": 384000 }
        },
        "deepseek-v4-flash": {
          "name": "DeepSeek V4 Flash",
          "limit": { "context": 1000000, "output": 384000 }
        }
      }
    }
  },
  "mcp": {
    "headroom": {
      "type": "local",
      "command": ["headroom", "mcp", "serve"],
      "enabled": true
    }
  }
}
```

Important: Only include model IDs that appear in the proxy's /v1/models
response. OpenCode validates config models against the proxy's model list.
The current DeepSeek model names are deepseek-flash and deepseek-v4-pro.
The retired deepseek-v4-flash and deepseek-v4-flash-vision-exp are still
accepted and billed at the Flash price; deepseek-chat and deepseek-reasoner
are deprecated compatibility aliases.

## Model comparison

All prices are USD per 1M tokens, at DeepSeek's off-peak tier. Peak hours —
Beijing 09:00-12:00 and 14:00-18:00, i.e. 01:00-04:00 and 06:00-10:00 UTC — cost
exactly twice these rates.

| Model | Input / Output (per 1M, off-peak) | Context | Max Output | Vision |
|---|---|---|---|---|
| deepseek-flash (V4.1-Flash) | $0.15 / $0.60 | 1M | 384K | yes |
| deepseek-v4-pro | $0.66 / $1.98 | 1M | 384K | no |

Both models support thinking mode for step-by-step reasoning (see below).

Switch models at any time with /model in OpenCode.

## 5. Start OpenCode

```bash
opencode
```

Run /models to confirm both DeepSeek models appear under "Headroom Proxy".
Select one with /model deepseek-flash or /model deepseek-v4-pro.
