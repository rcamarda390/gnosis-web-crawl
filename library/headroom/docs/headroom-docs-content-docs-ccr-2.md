---
title: "Reversible Compression (CCR): Phase 3: Response Handler"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ccr.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Reversible Compression (CCR): Phase 3: Response Handler."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-ccr.md
  - by-subject/headroom/docs/headroom-docs-content-docs-ccr-3.md
---

# Reversible Compression (CCR)

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/ccr.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Reversible Compression (CCR): Phase 3: Response Handler.

## Phase 3: Response Handler

When the LLM calls headroom_retrieve:

1. The Response Handler intercepts the tool call
2. Data is retrieved from the local cache (around 1ms)
3. The result is added to the conversation
4. The API call continues automatically

On the Anthropic and OpenAI proxy paths, only retrieval-only responses naming
the proxy's bare headroom_retrieve are resolved server-side. Mixed responses
and all MCP-registered retrieval aliases are forwarded for the client to execute.

Gemini CCR boundary

  Buffered native Gemini requests resolve headroom_retrieve server-side and
  return the model's final response. Streaming native Gemini requests keep the
  existing forwarding behavior. When a response contains headroom_retrieve
  alongside a client-owned function call, Headroom preserves both calls for the
  client instead of resolving the mixed response. Google's OpenAI-compatible Gemini endpoint can
  also return finish_reason=MALFORMED_FUNCTION_CALL on large function-response
  continuations after CCR retrieval; that separate limitation remains tracked in
  [issue #2041](https://github.com/headroomlabs-ai/headroom/issues/2041).
  Native Google batch contexts retain the effective forwarded Tool objects,
  including injected retrieval declarations and sibling Google Search or code
  execution tools. Continuations use those declarations alongside the original
  conversation rather than rebuilding a function-declaration wrapper.

## Phase 4: Context Tracker

Across multiple turns, the Context Tracker maintains awareness of all compressed content:

1. Remembers what was compressed in earlier turns
2. Analyzes new queries for relevance to compressed content
3. Proactively expands relevant data before the LLM asks

```
Turn 1: User searches for files
        -> 500 files compressed to 15, cached (hash=abc123)
        -> LLM answers with 15 files

Turn 5: User asks "What about the auth middleware?"
        -> Context Tracker detects "auth" may match cached content
        -> Proactively expands compressed data
        -> LLM finds auth_middleware.py in the full list
```

## Retrieving originals

CCR works automatically on the Anthropic and OpenAI proxy paths, but you can also retrieve cached data programmatically:

```ts twoslash
import { compress } from "headroom-ai";
import type { CCRConfig } from "headroom-ai";

// CCR is enabled by default when compressing through the proxy.
const result = await compress(messages, {
  model: "gpt-4o",
});

// Access compressed messages — CCR markers are embedded automatically
console.log(result.messages);

// CCR configuration options
const ccrConfig: CCRConfig = {
  enabled: true,
  injectTool: true,             // Inject headroom_retrieve tool
  injectRetrievalMarker: true,  // Add retrieval markers to compressed output
  feedbackEnabled: true,        // Learn from retrieval patterns
  storeMaxEntries: 1000,        // Max cached items
  storeTtlSeconds: 3600,        // Cache TTL
};
```
The full CCR loop -- markers injected, headroom_retrieve tool added to the
request, and the model's retrieval call resolved automatically -- only runs
through headroom proxy (headroom/proxy/handlers/*.py wire tool injection
and the response handler; the direct SDK client does not). Point an OpenAI
client at the proxy to get it:

```python
from openai import OpenAI

# Start `headroom proxy` first (defaults to port 8787); use --no-optimize
# for a passthrough baseline or --no-ccr to disable CCR specifically.
client = OpenAI(base_url="http://127.0.0.1:8787/v1", api_key="local")

response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
)
```
