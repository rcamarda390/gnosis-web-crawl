---
title: "Complexity Router: Lexical keyword classifier (retired)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/complexity-router.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Complexity Router: Lexical keyword classifier (retired)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-complexity-router.md
  - by-subject/bifrost/features/bifrost-features-complexity-router-5.md
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Complexity Router: Lexical keyword classifier (retired).

## Lexical keyword classifier (retired)

> [!WARNING]
>
> Retired. Earlier versions classified requests with weighted keyword lists for four tiers (simple_keywords, code_keywords, technical_keywords, reasoning_keywords). That scorer no longer runs, and tier_boundaries, conversation blending, and Complex overrides no longer apply. Old tier_boundaries are still accepted so existing configurations load.

What this means for existing deployments:

* Upgrades are safe. Old configurations still load. Until you configure Semantic or a decision model, no tier is published (complexity_mechanism: skipped).
* Keyword lists became phrase lists. Your entries are kept and mapped to three tiers: Simple stays Simple, Code and Technical become Medium, Reasoning becomes Complex. They are now reference phrases to embed, so short keywords like "debug" or "api" classify poorly; replace them with full example requests.
* Old logs are unchanged. Historical REASONING rows stay filterable, but update any routing rule that still matches "REASONING".

## Next Steps

> [card] [Routers](by-subject/bifrost/features/bifrost-features-routers.md)
>
> The replacement: classify requests and send each tier to its own model

> [card] [Moving from the Complexity Router](by-subject/bifrost/features/bifrost-features-routers.md)
>
> Move your settings and complexity\_tier rules to routers

> [card] [Routing Rules](by-subject/bifrost/providers/bifrost-providers-routing-rules.md)
>
> Full reference for CEL expressions, scope hierarchy, and rule chaining

> [card] [Provider Routing](by-subject/bifrost/providers/bifrost-providers-provider-routing.md)
>
> Understand how complexity routing fits into the full request routing pipeline
