---
title: "Proxy Server: Optional features (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Optional features (cont. 1)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-4.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-6.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Optional features (cont. 1).

## Optional features (cont. 1)

With LocalBackend, recovery reuses a row that committed before indexing failed
instead of inserting another memory, and refreshes its indexes. Reconciliation
is idempotent even when a cancelled SQLite update finishes late.

Automatic memory lookup renders a separate, bounded embedding query:

| Input | Maximum characters |
| --- | ---: |
| Entire query, including delimiters | 4096 |
| Latest user message tail | 2048 |
| Each recent tool-output tail | 512 |
| Each recent assistant-turn tail | 512 |

These are source-size limits, not token estimates. The local ONNX and
sentence-transformers embedders then use their actual tokenizer and configured
input window, including special tokens. When both sources are present, they
reserve room for the question and context separately; unused space can go to
the other source. Newest tool evidence is at the end of the context so retaining
its tail does not silently discard it behind a long question.

Remote embedders that do not expose a local tokenizer retain the character
limits; these do not guarantee an arbitrary remote model's token window.
The raw MemoryQuery fields stay unchanged, and SDK callers that render without
a budget still receive the full sources.

Anthropic's pre-upstream lookup keeps its existing 2.0-second deadline,
configured by ProxyConfig.anthropic_pre_upstream_memory_context_timeout_seconds.
Bounding the input limits embedding work; it is not a guarantee against cold
model initialization or a slow embedding server. Memory failures include the
exception representation, so an otherwise empty timeout is identifiable as
TimeoutError().

LLMLingua removed from the proxy CLI

The old LLMLingua proxy toggles are no longer part of the CLI. Headroom's proxy compression path uses ContentRouter plus the current built-in compressors, including Kompress where applicable.

## Savings profiles

The proxy uses a savings profile to control compression behavior — which messages get compressed, how aggressively, and whether to prioritize provider prefix-cache stability or raw savings. Only the env var survives across related tools (headroom wrap passes it to the proxy it launches).

```bash
# Switch to a different profile
HEADROOM_SAVINGS_PROFILE=agent-90 headroom proxy
```
