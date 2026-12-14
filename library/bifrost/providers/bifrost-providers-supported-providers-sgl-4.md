---
title: "SGLang: Caveats"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sgl.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use SGLang: Caveats."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sgl.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sgl-3.md
---

# SGLang

> Source: https://docs.getbifrost.ai/providers/supported-providers/sgl.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use SGLang: Caveats.

## Caveats

> [accordion] BaseURL Configuration Required
>
> Severity: High
> Behavior: BaseURL must be explicitly configured through sgl_key_config.url or network_config.base_url
> Impact: Requests fail without proper configuration
> Code: Requests call baseURLOrError before contacting SGL

> [accordion] Cache Control Stripped
>
> Severity: Medium
> Behavior: Cache control directives are removed from messages
> Impact: Prompt caching features don't work
> Code: Stripped during JSON marshaling

> [accordion] Parameter Filtering
>
> Severity: Low
> Behavior: OpenAI-specific fields filtered out
> Impact: prompt\_cache\_key, verbosity, store removed
> Code: filterOpenAISpecificParameters

> [accordion] User Field Size Limit
>
> Severity: Low
> Behavior: User field > 64 characters silently dropped
> Impact: Longer user identifiers are lost
> Code: SanitizeUserField enforces 64-char max
