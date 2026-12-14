---
title: "Routers: How a run works"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: How a run works."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-16.md
  - by-subject/bifrost/features/bifrost-features-routers-18.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: How a run works.

## How a run works

```mermaid theme={null}
graph LR
    A[Sampled requests<br/>in the window] --> B[Group by<br/>similarity]
    B --> C{Handled well<br/>today?}
    C -- yes --> X[Skipped]
    C -- no --> D[LLM writes<br/>phrases]
    D --> E[Tier model<br/>picks a tier]
    E --> F[Open suggestion]
```

1. Sample. While suggestions are on, a share of the requests the router classifies (sample_rate) is kept for lookback_days. When a run's window reaches back before sampling started, or suggestions are off, it first embeds the router's logged requests from that window (the same share, newest first).
2. Group. Up to max_clustered_requests requests are grouped by similarity in the router's embedding space. Up to ten times as many more are then counted into the groups found; requests past that bound are skipped and left out of the counts. So request counts cover the whole window only when it holds at most eleven times max_clustered_requests. Groups smaller than min_cluster_requests are dropped. A run raises that minimum to 0.1% of the requests it groups and counts, when that is larger.
3. Write phrases. The suggestion model reads each group's example requests and writes reference phrases for it. It skips a group that is not one kind of request, and a group your phrases already route well is not suggested. At most 200 groups are sent to the model per run, largest first.
4. Pick a tier. The tier model reads the phrases next to your router's own phrases for each tier and proposes one, with a confidence. When it is not confident, no tier is proposed and you choose.

Each suggestion says why the group is there:

## How a run works (cont. 1)

| Reason | Meaning |
| - | - |
| No match | Most of the group's requests match no phrase above the cutoff, so they get no tier |
| Weak match | The requests reach the proposed tier, but only through weak matches |
| Different tier | The requests confidently match phrases of a tier other than the one proposed |
| Mixed tiers | Similar requests are split across tiers today |
| Prompt template | The requests are one prompt template sent with different fills, so the phrases are written from the template |

Runs repeat safely. Each group is matched to the suggestions already stored. One you accepted or dismissed is left as it is, with no model call, so your decision sticks. An open one is refreshed in place. An open one that no group matches any more, or whose group is now covered by your phrases, is marked superseded. Grouping samples the window afresh each time, so two runs over the same traffic can produce somewhat different groups and counts.

A suggestion computed before the router's phrases last changed shows Phrases changed since (stale in the API). Run again, or test it against the current phrases, before you add it.
