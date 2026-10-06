---
title: "OpenCode: Caveats"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/opencode.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenCode: Caveats."
relates_to: ["bifrost-providers-supported-providers-opencode", "bifrost-providers-supported-providers-opencode-3"]
---

# OpenCode

> Source: https://docs.getbifrost.ai/providers/supported-providers/opencode.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenCode: Caveats.

## Caveats

<Accordion title="No Central Datasheet Entries Yet">
  **Severity**: Low
  **Behavior**: OpenCode models do not yet have entries in the central Bifrost pricing datasheet. Cost tracking and context window awareness require local overrides.
  **Resolution**: Use `pricing_overrides` in `config.json` (see [Pricing section](#pricing)) for per-model rates. Use `pricing_url` and `model_parameters_url` for context window sizes and capability metadata.
</Accordion>

<Accordion title="Error Format Differs from OpenAI">
  **Severity**: Low
  **Behavior**: OpenCode returns `{"type":"error","error":{"type":"...","message":"..."}}` instead of OpenAI's `{"error":{...}}` envelope. Bifrost's custom error converter handles this transparently.
  **Impact**: No user impact — error messages are correctly extracted and presented.
</Accordion>

<Accordion title="Go Models Are a Subset of Zen">
  **Severity**: Low
  **Behavior**: OpenCode Go exposes fewer models than Zen. Attempting to use a Zen-only model on Go (e.g., `big-pickle`) returns a model-not-found error.
  **Resolution**: Check [opencode.ai/docs/zen](https://opencode.ai/docs/zen) for the current Go model list, or query `/v1/models` on your Go endpoint.
</Accordion>

<Accordion title="Cache Behavior Varies by Underlying Model">
  **Severity**: Low
  **Behavior**: Prompt caching support depends on the underlying provider serving the model. Some models report `cached_tokens` in usage; others (e.g., DeepSeek V4 Flash on Go) may not cache at all.
  **Impact**: Cache-aware pricing only applies when cache tokens are reported. Verify model-specific cache behavior if you depend on cache cost savings.
</Accordion>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
