---
title: "Agent Orchestration: Digest routing"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/agent-orchestration.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Agent Orchestration: Digest routing."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-agent-orchestration.md
---

# Agent Orchestration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/agent-orchestration.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use Agent Orchestration: Digest routing.

## Digest routing

Route fields by how much exact wording they need at wake time.

| Field | Suggested handling | Why |
|---|---|---|
| Current task | Verbatim | It is instruction-bearing and changes the next action |
| Hard constraints | Verbatim | These are safety and acceptance boundaries |
| Definitions of done | Verbatim | The wording needs to survive every wake intact |
| Irreversible decisions | Verbatim summary plus retrievable backing detail | The summary stays short, the backing detail stays exact |
| Open threads | Compact summary plus CCR-backed backing detail | The live thread can shrink while the source stays recoverable |
| Learnings | Compact summary | They inform the next wake without needing exact prose |
| File/search/tool outputs | CCR-backed compression | These are large backing details that should stay retrievable |
| Prose notes | Compact summary, CCR-backed when bulky | Keep the digest readable without losing source detail |
| Bulk JSON-ish arrays | SmartCrusher or ContentRouter, with CCR-backed backing detail when needed | Structured blobs are usually the first thing to explode in size |

The important boundary is simple: instruction-bearing fields stay verbatim, or they get a verbatim compact summary plus retrievable backing detail. CCR-backed content is the backing detail, not the instruction itself.

Hard constraints stay verbatim; current task text stays verbatim; file/search/tool outputs use CCR-backed backing detail when they are large enough to compress.

## Integration modes

Choose the integration mode by where the orchestrator controls message assembly.

| Mode | Use when | Notes |
|---|---|---|
| Proxy | You want spawned agents and normal client traffic to pass through a local provider endpoint | Good for headroom proxy --mode cache and provider base URL routing |
| Library | The orchestrator owns message assembly and wants to shape the digest before launch | Best when the caller can decide what becomes stable prefix versus live digest |
| MCP | Agents need on-demand compression and retrieval tools | Best when headroom_retrieve should be available as a tool |
| Proxy plus MCP | You need traffic shaping and tool-level retrieval together | Useful when both the provider edge and the agent toolset matter |

## Local-first deployment

Keep the deployment local to the user or session:

- run one local proxy or MCP process per user session
- do not assume a central proxy
- treat the local CCR store as process-local unless the deployment explicitly shares it
- size the TTL for the longest realistic autonomous run
- assume a store can expire before the run finishes, then regenerate or re-read the source content

That model keeps the data boundary obvious. The orchestrator can still recover backing detail, but the cacheable prefix stays small and stable.

## Source-backed caveats

- Prompt-cache hits require a byte-identical stable prefix.
- CacheAligner identifies drift, it does not repair prompt assembly.
- CCR retrieval depends on store lifetime and stored hashes.
- Provider-neutral guidance still applies, so keep the guide away from Orcha-specific runtime claims.
- Use compression_strategy to read stored CCR intent, not payload shape.
