---
title: "headroom README: When to use · when to skip"
category: general
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use headroom README: When to use · when to skip."
relates_to:
  - by-subject/headroom/general/headroom-readme.md
  - by-subject/headroom/general/headroom-readme-6.md
  - by-subject/headroom/general/headroom-readme-8.md
---

# headroom README

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/README.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use headroom README: When to use · when to skip.

## When to use · when to skip

Use the library (compress()) when your own code builds the prompt: an API
that forwards tool results, logs, search hits, database rows or long chat
history to a model. It is a function over the message list, runs in-process with
no key and no network, and works anywhere Python runs, including sandboxes and
serverless functions.

Use the proxy or headroom wrap when you want savings on a coding agent or
any client you do not control, with no code changes, or when you want one shared
memory across several agents. Either way, compression is reversible: originals
stay retrievable through CCR for the configured TTL.

Skip it for short conversational prompts and prose: there is little to
compress, and blocks under the Kompress min_input_words floor come back
byte-identical. If your provider's native compaction already covers your traffic
and you do not need reversibility or cross-agent memory, you may not need
Headroom either. [Limitations](https://docs.headroomlabs.ai/docs/limitations)
has the full list.

<details>
<summary><b>Integrations — drop Headroom into any stack</b></summary>

| Your setup | Hook in with |
|---|---|
| Any Python app | compress(messages, model=…) |
| Any TypeScript app | await compress(messages, { model }) |
| Anthropic / OpenAI SDK | withHeadroom(new Anthropic()) · withHeadroom(new OpenAI()) |
| Vercel AI SDK | wrapLanguageModel({ model, middleware: headroomMiddleware() }) |
| LiteLLM | litellm.callbacks = [HeadroomCallback()] |
| LangChain | HeadroomChatModel(your_llm) |
| Agno | HeadroomAgnoModel(your_model) |
| Strands | [Strands guide](https://docs.headroomlabs.ai/docs/strands) |
| ASGI apps | app.add_middleware(CompressionMiddleware) |
| Multi-agent | SharedContext().put / .get |
| MCP clients | headroom mcp install |

</details>

<details>
<summary><b>What's inside</b></summary>

## When to use · when to skip (cont. 1)

- SmartCrusher — universal JSON: arrays of dicts, nested objects, mixed types. It keeps error items, values outside the normal statistical range, and first/last boundaries, selected from field-variance statistics rather than a keyword list.
- CodeCompressor — AST-aware for Python, JS/TS, Go, Rust, Java, C/C++, C#, PHP.
- Kompress-v2-base — our HuggingFace model, trained on agentic traces.
- Image compression — 40–90% reduction through a trained ML router.
- CacheAligner — flags volatile content that would bust a provider KV-cache prefix; never rewrites prompts.
- Live-zone compression — only new bytes are compressed (fresh tool output, the latest turn). The frozen prefix stays byte-identical, so the provider cache survives, and history is never dropped.
- CCR — reversible compression; the model retrieves originals on demand.
- Cross-agent memory — shared store with agent provenance and auto-dedup.
- SharedContext — compressed context passing across multi-agent workflows.
- headroom learn — plugin-based failure mining for Claude, Codex and Gemini.

</details>

<details>
<summary><b>Pipeline internals</b></summary>

One request lifecycle is shared by compress(), the SDKs and the proxy:

Setup → Pre-Start → Post-Start → Input Received → Input Cached →
Input Routed → Input Compressed → Input Remembered → Pre-Send →
Post-Send → Response Received

- Transforms do the work: CacheAligner → ContentRouter → SmartCrusher / CodeCompressor / Kompress-base, live-zone only. IntelligentContext and RollingWindow were retired in PR-B1.
- Pipeline extensions observe or customise lifecycle stages through on_pipeline_event(...).
- Compression hooks sit alongside the lifecycle as an additional extension seam.
- Proxy extensions are the integration seam for ASGI middleware, routes and startup policy.

Provider- and tool-specific behaviour lives under headroom/providers/, so core
orchestration stays focused on lifecycle, sequencing and policy:
