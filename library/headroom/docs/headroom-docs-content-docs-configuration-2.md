---
title: "Configuration: SDK Modes (default_mode / headroom_mode)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Configuration: SDK Modes (default_mode / headroom_mode)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-3.md
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Configuration: SDK Modes (default_mode / headroom_mode).

## SDK Modes (default_mode / headroom_mode)

These modes apply to SDK usage via HeadroomClient(default_mode=...) or per-request headroom_mode=.... They are not the same as the proxy --mode flag.

| Mode | Behavior | Use Case |
|------|----------|----------|
| audit | Observes and logs, no modifications | Production monitoring, baseline measurement |
| optimize | Applies safe, deterministic transforms | Production optimization |
| simulate | Returns plan without API call | Testing, cost estimation |

> Proxy --mode is a separate axis: --mode cache (the default) freezes prior turns so the provider's prefix cache is never busted, which is where the savings come from on a real agent workload. --mode token maximizes visible per-request compression at the cost of cache stability; prefer cache unless you are specifically diagnosing compression numbers. The proxy does not accept audit, optimize, or simulate.

## SDK Configuration

```ts twoslash
import { HeadroomClient } from 'headroom-ai';

// Reads from HEADROOM_BASE_URL and HEADROOM_API_KEY automatically
const client = new HeadroomClient();

// Or configure explicitly
const explicit = new HeadroomClient({
  baseUrl: 'http://localhost:8787',
  apiKey: 'your-api-key',
  timeout: 30_000,
  fallback: true,
  retries: 2,
});
```
```python
from headroom import HeadroomClient, OpenAIProvider
from openai import OpenAI

client = HeadroomClient(
    original_client=OpenAI(),
    provider=OpenAIProvider(),

    # Mode: "audit" (observe only) or "optimize" (apply transforms)
    default_mode="optimize",

    # Enable provider-specific cache optimization
    enable_cache_optimizer=True,

    # Enable query-level semantic caching
    enable_semantic_cache=False,

    # Override default context limits per model
    model_context_limits={
        "gpt-4o": 128000,
        "gpt-4o-mini": 128000,
    },

    # Database location (defaults to temp directory)
    # store_url="sqlite:////absolute/path/to/headroom.db",
)
```

## Per-Request Overrides

Override configuration for individual requests:

```ts twoslash
import { compress } from 'headroom-ai';

const result = await compress(messages, {
  model: 'gpt-4o',
  tokenBudget: 100_000,
  timeout: 15_000,
});
```
```python
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[...],

    # Override mode for this request
    headroom_mode="audit",

    # Reserve more tokens for output
    headroom_output_buffer_tokens=8000,

    # Keep last N turns (don't compress)
    headroom_keep_turns=5,

    # Skip compression for specific tools
    headroom_tool_profiles={
        "important_tool": {"skip_compression": True}
    },
)
```

## Proxy upstream override (x-headroom-base-url)

When using the proxy, send the x-headroom-base-url request header to route a
single request to a different upstream instead of the configured provider URL.
This lets a client that speaks a provider's wire format authenticate against a
compatible gateway (for example an OpenAI-compatible endpoint, or an
Anthropic-Messages gateway such as OpenCode Zen) without changing the proxy
configuration.

The header is honored by the OpenAI-compatible routes, the Anthropic Messages
route (POST /v1/messages), and the generic passthrough route. The proxy
forwards the request to <x-headroom-base-url> + the original request path
(e.g. /v1/messages). An empty or whitespace-only value is ignored and the
configured upstream is used.

```bash
curl http://127.0.0.1:8787/v1/messages \
  -H "content-type: application/json" \
  -H "anthropic-version: 2023-06-01" \
  -H "x-headroom-base-url: https://opencode.ai/zen/go" \
  -H "x-api-key: <gateway-api-key>" \
  -d '{"model":"glm-5.2","max_tokens":16,"messages":[{"role":"user","content":"hi"}]}'
```

When HEADROOM_STRIP_INTERNAL_HEADERS is enabled (the default), the proxy
reads this header for routing and then strips it before forwarding upstream.

#### Configured secret headers are not sent to arbitrary upstreams

ANTHROPIC_TARGET_API_HEADERS / OPENAI_TARGET_API_HEADERS hold operator
secrets. Because x-headroom-base-url is chosen by the *client*, those headers
are only attached when the destination is one the operator designated:
