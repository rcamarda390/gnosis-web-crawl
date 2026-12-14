---
title: "Routers: Configure suggestions (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Configure suggestions (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-18.md
  - by-subject/bifrost/features/bifrost-features-routers-20.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Configure suggestions (cont. 2).

## Configure suggestions (cont. 2)

| Field | Type | Default | Description |
| - | - | - | - |
| enabled | boolean | Required | Sample requests and run on the schedule. With false, runs start only on demand |
| sample_rate | number | 0.1 | Share of classified requests sampled, above 0 and at most 1 |
| lookback_days | integer | 7 | Days of traffic a run reads, and how long samples are kept (1 to 90, never longer than log retention) |
| schedule.every | string | 1d | Interval: 1h to 23h, 1d to 30d, or 1w to 4w |
| schedule.start_at | string | 1970-01-01T03:00:00Z | First run, in RFC 3339. Also sets the time of day of later runs, in UTC |
| max_clustered_requests | integer | 20000 | Most requests one run groups (1,000 to 100,000) |
| min_cluster_requests | integer | 6 | Smallest group a suggestion is written for (2 to 1,000) |
| provider, model | string | The llm block's model | Chat model that writes phrases. Set both or neither. A run without one fails |
| instructions | string | Shipped instructions | Replaces the phrase-writing instructions (max 8,000 characters). The output and safety rules are always added |
| tier.classifier | string | llm | How a suggestion's tier is decided: llm or decision |
| tier.provider, tier.model | string | The phrase model, or the decision model | Model that decides tiers |
| tier.prompt | string | Generated each run | llm only: the whole tier prompt (max 16,000 characters) |
| tier.instructions, tier.criteria | | Generated from the router | decision only: the choice question and each tier's definition, signals, and examples |

> [!NOTE]
>
> A run makes at most three model calls per group it sends (up to two phrase attempts and one tier decision), on your provider keys, and records their cost on the run. GET .../suggestions/runs/estimate gives the most model calls a run would make before you start it.

## Review and apply suggestions

Suggestions tab with a run over the last 7 days that analyzed 5,002 requests into 77 groups, its breakdown, the Simple, Medium and Complex drop targets, and request groups with their request counts, reason, today's tier split and proposed tier

The run card shows the last run: its window, how many requests it analyzed, how many groups it suggested, and when the next run is. How did … become … groups? breaks the count down step by step. Re-run starts a run over a window you pick.

Below it, each request group shows its requests, why it is there with today's tier split, and the proposed tier. Show details adds the nearest existing phrase and its similarity, the tier model's reasoning, and example requests.

An expanded suggestion explaining that its requests match no phrase closely enough, with the nearest phrase at 0.37 similarity below the 0.40 cutoff, the tier model's reason for choosing Medium, and five example requests about explaining OAuth

1. Accept a group to add its phrases to the proposed tier, or use Set tier (or drag it onto a tier) to choose another. Accept all proposed and Set selected to work on many groups at once. Select × to dismiss a group; later runs will not suggest it again.
2. Accepted groups go into a Draft. They are not live yet.
3. Select Review impact on the draft bar to see what the draft would do to recent traffic (see Estimating impact).
4. Select Apply to save the phrases, or Discard to drop the draft.

Applying saves the phrases like any phrase change, so the router re-embeds them in the background (see Status and warmup) and the applied suggestions are marked accepted.
