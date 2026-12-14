---
title: "OpenCode: Pricing"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/opencode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenCode: Pricing."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-opencode.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-opencode-2.md
---

# OpenCode

> Source: https://docs.getbifrost.ai/providers/supported-providers/opencode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenCode: Pricing.

## Pricing

OpenCode Zen pricing is publicly available at [opencode.ai/docs/zen](https://opencode.ai/docs/zen). OpenCode Go pricing is subscription-based. Bifrost does not yet include OpenCode entries in the central [pricing datasheet](https://getbifrost.ai/datasheet).

### Pricing Overrides

Until central datasheet entries are available, use pricing_overrides in your configuration to set per-model rates. These take precedence over the datasheet:

```json theme={null}
{
  "providers": {
    "opencode-zen": {
      "keys": [{ "value": "env.OPENCODE_API_KEY", "models": ["*"] }]
    }
  },
  "pricing_overrides": [
    {
      "id": "deepseek-v4-flash-zen",
      "name": "DeepSeek V4 Flash on Zen",
      "scope_kind": "provider",
      "provider_id": "opencode-zen",
      "match_type": "exact",
      "pattern": "deepseek-v4-flash",
      "request_types": ["chat_completion"],
      "pricing_patch": "{\"input_cost_per_token\":1.4e-07,\"output_cost_per_token\":2.8e-07,\"cache_read_input_token_cost\":2.8e-08}"
    },
    {
      "id": "gpt-5-nano-zen",
      "name": "GPT 5 Nano on Zen",
      "scope_kind": "provider",
      "provider_id": "opencode-zen",
      "match_type": "exact",
      "pattern": "gpt-5-nano",
      "request_types": ["chat_completion"],
      "pricing_patch": "{\"input_cost_per_token\":5.0e-08,\"output_cost_per_token\":4.0e-07}"
    }
  ]
}
```

For context window sizes and model capability metadata, point pricing_url and model_parameters_url to local JSON files with per-model entries. See the [Pricing & Model Parameters](by-subject/bifrost/providers/bifrost-providers-supported-providers-overview.md) guide for details.

## Unsupported Features

| Feature | Reason |
| - | - |
| Embedding | Not offered by OpenCode API |
| Image Generation | Not offered by OpenCode API |
| Speech/TTS | Not offered by OpenCode API |
| Transcription/STT | Not offered by OpenCode API |
| Batch Operations | Not offered by OpenCode API |
| File Management | Not offered by OpenCode API |
| WebSocket Responses | Not offered by OpenCode API |

## Caveats

> [accordion] No Central Datasheet Entries Yet
>
> Severity: Low
> Behavior: OpenCode models do not yet have entries in the central Bifrost pricing datasheet. Cost tracking and context window awareness require local overrides.
> Resolution: Use pricing_overrides in config.json (see Pricing section) for per-model rates. Use pricing_url and model_parameters_url for context window sizes and capability metadata.

> [accordion] Error Format Differs from OpenAI
>
> Severity: Low
> Behavior: OpenCode returns {"type":"error","error":{"type":"...","message":"..."}} instead of OpenAI's {"error":{...}} envelope. Bifrost's custom error converter handles this transparently.
> Impact: No user impact — error messages are correctly extracted and presented.

> [accordion] Go Models Are a Subset of Zen
>
> Severity: Low
> Behavior: OpenCode Go exposes fewer models than Zen. Attempting to use a Zen-only model on Go (e.g., big-pickle) returns a model-not-found error.
> Resolution: Check [opencode.ai/docs/zen](https://opencode.ai/docs/zen) for the current Go model list, or query /v1/models on your Go endpoint.

> [accordion] Cache Behavior Varies by Underlying Model
>
> Severity: Low
> Behavior: Prompt caching support depends on the underlying provider serving the model. Some models report cached_tokens in usage; others (e.g., DeepSeek V4 Flash on Go) may not cache at all.
> Impact: Cache-aware pricing only applies when cache tokens are reported. Verify model-specific cache behavior if you depend on cache cost savings.
