---
title: "Routers: Decision model classifier (cont. 4)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Decision model classifier (cont. 4)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-11.md
  - by-subject/bifrost/features/bifrost-features-routers-13.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Decision model classifier (cont. 4).

## Decision model classifier (cont. 4)

> [accordion] COMPLEX
>
> Definition: Advanced expertise combined with substantial reasoning, derivation, design, or synthesis.
>
> Signals
>
> * Several dependent reasoning stages, or a nontrivial derivation or proof using multiple concepts
> * A novel approach, difficult algorithm, or difficult debugging is required
> * Combine advanced subject knowledge with conflicting evidence or many interacting constraints
> * A plausible mistake is hard to detect without deep analysis
>
> Examples
>
> * Derive a result from multiple conditions
> * Design an efficient solution where tradeoffs matter
> * Combine specialized concepts to resolve competing interpretations across several sources
> * Find the cause of a difficult, previously unexplained failure

GET /api/routing/model-routers/defaults returns these defaults as decision_defaults.

#### How your guidance combines with the defaults

* Each field is overridden on its own. Setting only COMPLEX.signals keeps the shipped Complex definition and examples, and leaves Simple and Medium unchanged.
* A list replaces the default list; it does not add to it. To add one signal, send the default signals plus your new one. Anything you leave out is no longer sent.
* An omitted or empty field uses the default. A field that exactly matches the default is stored as "use the default", so it picks up improvements to the shipped guidance in later releases.
* Entries are trimmed and exact duplicates removed. Case and order are kept as you wrote them.
* Only SIMPLE, MEDIUM, and COMPLEX are accepted as tier keys, in upper case. An unknown tier or field name is rejected on save, so a typo cannot silently fall back to the default.

The same guidance is used when the decision model runs as the semantic fallback.

#### Writing good guidance

Start with the defaults, and change them only where the logs show tiers landing wrong.

## Decision model classifier (cont. 5)

* Describe the work, not the topic. "Requires designing across several interacting components" generalizes. "Mentions Kubernetes" routes every Kubernetes question to one tier, including "what is a pod?".
* Keep tier boundaries distinct. When a Medium signal and a Complex signal both fit a request, the decision model has to guess. Separate them by degree, for example "a few dependent steps" versus "several dependent reasoning stages".
* Write examples as concrete tasks. "Refactor a module and update every caller" is better than "refactoring". Vary the domains in each tier so the decision model does not learn that one subject always means one tier.
* Do not use length or tone as a signal. The decision model is told to ignore them, so a signal like "long prompts" works against the fixed rules.
* Keep it short. Every definition, signal, and example is sent with every classification, so longer guidance costs more input tokens on each request.

#### Conversation window, timeout, and cost
