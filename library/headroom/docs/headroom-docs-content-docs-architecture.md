---
title: "Architecture"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/architecture.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Architecture."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-architecture-2.md
---

# Architecture

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/architecture.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Architecture.

Headroom sits between your application and the LLM provider. It intercepts the request, compresses the parts that carry the most redundant tokens — tool outputs, file reads, logs, search results — and forwards the optimized request upstream. The provider's response is returned unchanged.

## High-level flow

```
+---------------------------------------------------------------+
|                       YOUR APPLICATION                        |
+---------------------------------------------------------------+
                               |
                               v
+---------------------------------------------------------------+
|                           HEADROOM                            |
|    Proxy (FastAPI)   ·   Python compress()   ·   TS compress() |
|                               |                               |
|                               v                               |
|        Transform pipeline  ──▶  ContentRouter                 |
|      (detect content type, route to one compressor)           |
|                               |                               |
|                               v                               |
|             Backend  (direct · LiteLLM · any-llm)             |
+---------------------------------------------------------------+
                               |
                               v
+---------------------------------------------------------------+
|         OPENAI · ANTHROPIC · GOOGLE · BEDROCK · 100+          |
+---------------------------------------------------------------+
```

## Entry points

Headroom can be used three ways, all feeding the same compression pipeline:

| Entry point | How it works | Code changes |
|-------------|-------------|--------------|
| Proxy mode | Run headroom proxy and point your client's base URL at it | Zero — just change the base URL |
| SDK mode | Call compress() (Python or TypeScript) on your messages before you send them, or wrap an existing client with HeadroomClient for automatic per-call optimization and stats | Minimal — one function call, or a client wrapper |
| Integrations | LangChain, Vercel AI SDK, Agno, Strands, LiteLLM, MCP adapters | Framework-specific setup |

In proxy mode the server is a FastAPI app with per-provider handlers (Anthropic, OpenAI, Gemini, Bedrock) that each run the same compression pipeline before forwarding through the selected [backend](https://github.com/docs/proxy#cloud-providers).

## The compression pipeline

The proxy assembles a small, ordered pipeline. Every transform is independent, safe to skip, and fails open — on any error it returns the content unchanged and the request still goes through.

1. Tool-result interceptor *(canary opt-in)* — light structural interceptors such as ast-grep Read outlining. Requires HEADROOM_ROLLOUT_CHANNEL=canary plus --intercept-tool-results.
2. CacheAligner *(off by default)* — a detector that reports dynamic-prefix drift (dates, UUIDs, session tokens). It never mutates, moves, or rewrites content. It is disabled by default and hard-disabled inside the proxy; it exists to surface prefix-stability metrics, not to change your messages.
3. ContentRouter — the workhorse that does essentially all of the compression. See below.

The pipeline never drops or reorders messages. Earlier versions shipped a "context manager" stage (rolling-window / intelligent-context scoring) that deleted old turns to make the request fit the context window. That stage was removed — the pipeline no longer runs any dropping/scoring logic, and the RollingWindowConfig, IntelligentContextConfig, and ScoringWeights classes are gone from the Python package (the TypeScript SDK's types still export the equivalent field names, but wired to nothing). Headroom now does *live-zone-only* compression: it compresses content in place and leaves the message list intact. See [Context Management](https://github.com/docs/context-management).
