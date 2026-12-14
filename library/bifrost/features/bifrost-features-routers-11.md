---
title: "Routers: Decision model classifier (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Decision model classifier (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-10.md
  - by-subject/bifrost/features/bifrost-features-routers-12.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Decision model classifier (cont. 2).

## Decision model classifier (cont. 2)

| Model | provider | model |
| - | - | - |
| Nimble | Your [custom provider](by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md) | nimble-latest |

The question, rules, and tier guidance are the same for every model, but results differ:

* Context window. All tier guidance is sent on every request. Laya's english checkpoint reads only 512 tokens (multilingual reads 1,024) and truncates the rest, which shows in the decision's usage.truncated. Keep guidance short.
* Cold starts. A model that has to load or wake up can exceed the timeout, and that request goes unclassified: clef-flash takes 4-6 seconds cold, Laya loads a checkpoint that was not preloaded, and Nimble on Modal takes minutes to wake. Keep these models loaded, or raise decision.timeout (see [Self-Hosted Decision Models](by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md)).
* Re-check after switching. Guidance tuned for one model may need adjusting for another. Compare the tier distribution in the logs before and after.

#### Tier guidance

Each tier has three parts. The decision model reads all of them, for every tier, on every request:

| Part | What it is | Limit |
| - | - | - |
| Definition | What the tier covers, in one or two sentences | 500 characters |
| Signals | Properties of the *work* that place a request in the tier: the knowledge it needs, the number of steps, how much interpretation it takes | 12 items, 300 characters each |
| Examples | Short, concrete tasks that belong in the tier. They anchor borderline cases | 12 items, 300 characters each |

These are the shipped defaults:

## Decision model classifier (cont. 3)

> [accordion] SIMPLE
>
> Definition: Direct work answerable from the request itself or common knowledge in one straightforward step, with little interpretation.
>
> Signals
>
> * The needed information is stated in the request or is common, broadly familiar knowledge
> * Perform one basic calculation using a familiar operation, or a simple transformation
> * The request is clear and does not depend on specialist knowledge or meaningful interpretation
>
> Examples
>
> * Extract a value stated in a passage
> * Answer a direct everyday question using common knowledge
> * Reformat text or perform basic arithmetic

> [accordion] MEDIUM
>
> Definition: Focused work that needs subject-specific knowledge not supplied in the request, or an established method applied across a few steps, even when the question is short or asks for one answer.
>
> Signals
>
> * Answer a focused technical or academic question using subject knowledge not stated in the prompt
> * Apply an established concept or method to the facts provided
> * Combine a few dependent steps, calculations, or pieces of evidence
> * Complete standard analysis or implementation with limited design choices
> * Interpret moderate ambiguity or several ordinary constraints
>
> Examples
>
> * Answer a focused question that relies on established subject-matter knowledge
> * Solve a routine multi-step word problem
> * Apply a standard formula or method to provided facts
> * Interpret a short technical or study summary
> * Make a focused code change with a known approach
