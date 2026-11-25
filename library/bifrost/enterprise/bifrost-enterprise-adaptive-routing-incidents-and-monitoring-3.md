---
title: "Incidents and Monitoring: The incidents page"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Incidents and Monitoring: The incidents page."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring-4.md
---

# Incidents and Monitoring

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incidents and Monitoring: The incidents page.

## The incidents page

Open Adaptive Routing > Incidents in the sidebar.

The Incidents page with search, sort and the time window, four figures for incidents, needs attention, median time to resolve and longest ongoing, and a table of incidents with when they opened, duration, status, where, cause and what adaptive routing did

| Figure | Meaning |
| - | - |
| Incidents | Incidents that match the filters, out of the window's total when a filter is on. |
| Needs attention | Incidents waiting on an operator. Click to list them. |
| Median time to resolve | Median duration of resolved incidents. Incidents waiting for traffic or no longer observed are left out, since neither is a confirmed recovery. |
| Longest ongoing | The longest open incident. Click to list open incidents, longest first. |

Each row shows when the incident opened, how long it lasted, its status, where it happened, its cause and what adaptive routing did about it: Held the key, Moved traffic off, Gave it less traffic, and how many times it checked a held key. The chart button shows the incident on the dashboard timeline.

Filter by status, provider, model, reason, worst state, scope, region and node; each value shows how many incidents it matches. Search matches provider, model or key. Sort by needs attention first, newest, oldest, longest or shortest. The page shares the dashboard's time window, Live mode and filters, so moving between them keeps your view.

## Incident details

Click an incident on either page to open its details. Use the arrows to move through the list.

Incident details open over the dashboard for a key out of quota that is now recovering, showing the overview, figures, a recent key edit, the impacted nodes and the events

| Section | What it shows |
| - | - |
| Overview | What happened, the status, provider, model, keys, nodes affected, duration, the state now and the worst state, and the reason. |
| Held key | While a key is held: the provider's reason and message, how long it has been held, the next check, and Release key. For a reason that needs attention, what to do and a link to the provider. |
| Figures | Requests failed and saved during the incident, the change in its share of traffic, failed checks, and requests refused again after the wait or kept on it with redirecting off. |
| Recent changes | Edits and removals of its keys, edits of its provider and changes to the adaptive routing settings, from 15 minutes before the incident until it ended. A key edit here often explains a recovery. |
| Impacted nodes | Each node's part of the incident and its state now. From peer marks a node that held the key because another node saw the refusal first. |
| Events | What adaptive routing did, in order: state changes, holds, checks, releases and recovery. |
| What would help | Changes the incident's requests point to, with a link to make them. |
| Settings in effect | The adaptive routing settings when the incident opened. Mixed means nodes ran different settings; hover for each node. |
