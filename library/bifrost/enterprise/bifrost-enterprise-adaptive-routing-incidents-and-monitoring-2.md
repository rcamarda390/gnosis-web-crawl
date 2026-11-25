---
title: "Incidents and Monitoring: Health over time"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Incidents and Monitoring: Health over time."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring-3.md
---

# Incidents and Monitoring

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incidents and Monitoring: Health over time.

## Health over time

The timeline has one row per provider and model. Expand a row to see its keys.

* Each dot covers a stretch of time. Its colour is the worst state on any selected node in that stretch, and the filled share of the dot is how many nodes were in that state. Hover a dot for each node; click it to see what happened in that stretch.
* A hatched dot is a key held because the provider refused it.
* A grey dashed dot means no node was recording, because the cluster was down or history was off.
* A small mark on a dot, with a matching mark on the time axis, means a node wrote no samples for part of that stretch, for example because its process was paused.
* The Incidents lane above the rows shows each incident as a bar over the time it lasted. Click a bar to open the incident.
* Drag across the timeline to zoom into a range, or use the zoom buttons.

Timeline legend. States: Healthy, Degraded, Degraded on some nodes with a partly filled dot, Failed, Recovering. Marks: Held with red hatching, Held for a rate limit with amber hatching, No data as a dashed grey dot, and Missing samples as a small mark on the dot.

The ? next to Health over time shows the same legend in the app.

The chart button at the end of a row opens its routing score: the score each node gave the provider or key over time, out of 100. Pick a node to see what lowered the score (error, latency and load penalties) and what raised it (the recovery boost). Each is its own score out of 100, combined inside adaptive routing, so they do not add up to the gap below 100.

The OpenAI gpt-4o row open with 1 key held, prod-key-2 showing a Held chip, and the routing score of prod-key-3 for one node: the score falls while the error and latency penalties rise, drops into a Failed stretch, and climbs back with the recovery boost, with the weight breakdown for the hovered moment beside the chart

## Health over time (cont. 1)

A provider row with held keys shows N keys held, and each held key row shows a Held chip. Click either to open [Held keys](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md).

## Incidents

An incident is one problem adaptive routing saw, on one of:

* Provider · model: a provider failing or degraded for a model.
* Key on a model: one key failing or held for one model.
* Key, every model: one key held for every model, such as a rejected credential.

What every node saw of the same problem is merged into one incident, with each node's part shown in its details.

## Statuses

| Status | Meaning |
| - | - |
| Needs attention | Adaptive routing can't fix this on its own. The incident says what to do. |
| Mitigated | Adaptive routing keeps traffic off it while it fails, so there is nothing to do unless it lasts. |
| Recovering | Back in rotation with a reduced share of traffic. It is marked recovered once it serves its share cleanly. |
| Resolved | It recovered and serves normally again. |
| Waiting for traffic | It was recovering, but no request has reached it for an hour, so nothing showed it recovered. Requests reaching it again will. |
| No longer observed | Its nodes stopped reporting, or history was switched off on them, before it recovered. |

An incident needs attention when:

| Why | What to do |
| - | - |
| The provider keeps rejecting the key | Replace the key in the provider's settings. A key change clears the hold and adaptive routing checks the new key on its own. Or release the key to check it now. |
| The key is out of quota | Raise the quota with the provider, or release the key once it has room. |
| Requests are failing with no healthy key or provider to send them to | Add another key to the provider, or a fallback provider to the requests or a routing rule. A provider that is down comes back on its own once it answers again. |
| Requests that name the provider keep failing because redirecting is off | Turn on Redirect Away from Failing Providers in the settings. |

A held key stops needing attention once its hold is released.
