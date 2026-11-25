---
title: "Troubleshooting: No Token Savings"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Troubleshooting: No Token Savings."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting.md
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-3.md
---

# Troubleshooting

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Troubleshooting: No Token Savings.

## No Token Savings

Symptom: stats['session']['tokens_saved_total'] is 0.

Diagnosis:

```python
stats = client.get_stats()
print(f"Mode: {stats['config']['mode']}")          # Should be "optimize"
print(f"SmartCrusher: {stats['transforms']['smart_crusher_enabled']}")
```

Common causes:

- Mode is audit (observation only, no modifications)
- Messages do not contain tool outputs
- Tool outputs are below the 200-token threshold
- Data is not compressible (high uniqueness, code, grep results)

Solutions:

```ts twoslash
import { compress } from 'headroom-ai';

// Ensure the proxy is running in optimize mode
// (default, unless --no-optimize was passed)
const result = await compress(messages, { model: 'gpt-4o' });
console.log(`Saved: ${result.tokensSaved} tokens`);
console.log(`Compressed: ${result.compressed}`);
```
```python
# 1. Ensure mode is "optimize"
client = HeadroomClient(
    original_client=OpenAI(),
    provider=OpenAIProvider(),
    default_mode="optimize",  # NOT "audit"
)

# 2. Or override per-request
response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
    headroom_mode="optimize",
)

# 3. Lower the compression threshold
config = HeadroomConfig()
config.smart_crusher.min_tokens_to_crush = 100  # Default is 200
```

## Dashboard shows 0 compressed/saved tokens after upgrading to 0.31.0

Symptom: After upgrading from 0.27.0 to 0.31.0, the dashboard's compression / "Tokens Saved" figures read ~0, even though total token spend is the same or lower than before.

Cause: This is a default-mode change, not a regression. 0.31.0 ships the coding savings profile as the out-of-box default, and coding runs the proxy in cache mode (see [Savings profiles](https://github.com/docs/proxy#savings-profiles)). Cache mode freezes the provider prefix and compresses only the newest turn *delta* — this deliberately avoids busting the provider's prompt cache. So the compression figure is small, and the savings shift to cheaper prefix-cache reads (cached input tokens are billed at a fraction of list price). On a short prompt there is little delta to compress, so the compression tile can read ~0 while your actual cost still drops.

Where the savings show up: Look at the Prefix Cache Impact panel and the Compression vs Cache tile on the dashboard — these reflect cache-read savings rather than per-request compression. The headline "Tokens Saved" tile only counts compression, so in cache mode it understates the real benefit.

To get 0.27.0-style compression numbers back: run the proxy in token mode, which prioritizes visible compression. Use this to compare or diagnose, not as a permanent setting — cache is the default because prefix-cache stability is usually worth more on a real agent workload than a larger headline compression number:

```bash
# Per run
headroom proxy --mode token

# Or pick a token-mode profile
HEADROOM_SAVINGS_PROFILE=balanced headroom proxy   # ~70% target
HEADROOM_SAVINGS_PROFILE=agent-90 headroom proxy   # ~90% target
```

Trade-off: token mode maximizes visible compression but rewrites prior turns, which can reduce provider prefix-cache hits — so raw compression goes up while cache-read savings go down. Cache mode is the default because, for long coding sessions, preserving the prefix cache usually wins overall.
