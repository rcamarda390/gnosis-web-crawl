---
title: "Complexity Router"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/complexity-router.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Complexity Router."
relates_to:
  - by-subject/bifrost/features/bifrost-features-complexity-router-2.md
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Complexity Router.

> Deprecated: classify requests into complexity tiers for routing rules. Routers replace it in v3.0.0.

> [!WARNING]
>
> Deprecated. The Complexity Router, the complexity_tier routing-rule variable, governance.complexity_analyzer_config in config.json, the Helm complexityAnalyzerConfig value, and the /api/routing/complexity-analyzer-* endpoints will be replaced by [Routers](by-subject/bifrost/features/bifrost-features-routers.md) in Bifrost v3.0.0. With Routers, you can create multiple routers, each with its own classifier and models, and each tier goes to its own model with no routing rules to write.
>
> Your current setup keeps working until then, and v3.0.0 will migrate it to routers. We recommend moving to Routers for both existing and new setups; see [Moving from the Complexity Router](by-subject/bifrost/features/bifrost-features-routers.md).

## Overview

The Complexity Router assigns each incoming request a Simple, Medium, or Complex tier, using a decision model, semantic reference phrases, or an LLM classifier.

The tier is exposed as a flat string variable (complexity_tier) in Bifrost's CEL routing engine, so you can write routing rules like:

```cel theme={null}
complexity_tier == "COMPLEX"
complexity_tier in ["MEDIUM", "COMPLEX"]
```

Classification runs only when a routing rule references complexity_tier. If it produces no tier (the classifier is unavailable, times out, or finds no match), the complexity rule does not match and the request continues through normal routing.

> [!NOTE]
>
> [Routers](by-subject/bifrost/features/bifrost-features-routers.md) do not set complexity_tier. Rules that use it keep reading it from the Complexity Router until you move them. When a request matches such a rule and a router also takes it, the request is classified twice.

## Classifiers

The Complexity Router uses the same classifiers and settings as Routers. They are documented on the Routers page:

* [Choosing a classifier](by-subject/bifrost/features/bifrost-features-routers.md): the decision model, Semantic, and the LLM classifier compared.
* [Decision model classifier](by-subject/bifrost/features/bifrost-features-routers.md): [choosing the decision model](by-subject/bifrost/features/bifrost-features-routers.md), [tier guidance](by-subject/bifrost/features/bifrost-features-routers.md), and [timeout, confidence, and cost](by-subject/bifrost/features/bifrost-features-routers.md).
* [Semantic classifier](by-subject/bifrost/features/bifrost-features-routers.md): [reference phrases](by-subject/bifrost/features/bifrost-features-routers.md) and how much conversation to embed.
* [LLM classifier](by-subject/bifrost/features/bifrost-features-routers.md): a chat model that names the tier from a prompt you can edit.
* [Fallback classifiers](by-subject/bifrost/features/bifrost-features-routers.md): the decision model or an LLM answering when no phrase matches.
* [Session-aware routing](by-subject/bifrost/features/bifrost-features-routers.md): keeping a session on its highest tier.
* [Which requests can be classified](by-subject/bifrost/features/bifrost-features-routers.md).

## Configuration

Pick a classifier, then configure it. The decision model needs its provider configured with an enabled key (or keyless). Semantic needs an embedding provider and model with an enabled key. The dashboard warns about missing or broken keys.
