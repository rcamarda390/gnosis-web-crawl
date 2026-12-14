---
title: "Data Access Control (DAC): What each scope can see"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/data-access-control.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Data Access Control (DAC): What each scope can see."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control-3.md
---

# Data Access Control (DAC)

> Source: https://docs.getbifrost.ai/enterprise/data-access-control.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Data Access Control (DAC): What each scope can see.

## What each scope can see

The table below describes what a person sees on each page.

| Data | Own data | Team data | Business unit data | Customer data |
| - | - | - | - | - |
| Users | Themselves | + their teammates | + people in their business units | + every member of every team and business unit under their customers |
| Teams | Teams they are on or created | Same | Same | + every team under their customers |
| Business units | Business units they are in or created | Same | Same | + every business unit under their customers |
| Customers | Customers of their teams and keys, and customers they created | Same | + customers of their business units | + every customer they reach |
| Virtual keys | Keys assigned to them or that they created | + keys owned by their teams, and keys of their teammates | + keys owned by their business units, and keys of business unit members | + every key owned by a team, business unit, or customer under their customers, and members' keys |
| Request logs and MCP logs | Requests they made or made with their keys | + requests by members, and requests made with team-owned keys | + requests by members, and requests attributed to their business units | + requests attributed to any team, business unit, or customer under their customers |
| Dashboards and analytics | Built only from the requests they can see | Same | Same | Same |
| Prompts | Prompts they wrote | + prompts by teammates and prompts of their teams | + prompts by business unit members | + prompts by members and prompts of teams under their customers |
| Routing rules | Global rules, rules for themselves, and rules on keys they can see | + rules for their teams | Same as own data (there are no business unit rules) | + rules for teams and customers under their customers |
| Routers | Routers whose routing is global, for themselves, or on keys they can see | + routers for their teams | Same as own data (there are no business unit routers) | + routers for teams and customers under their customers |

## What each scope can see (cont. 1)

| Data | Own data | Team data | Business unit data | Customer data |
| - | - | - | - | - |
| Audit logs | Changes they made | + changes made by members | Same | Same |
| Roles | Their own role, roles their members hold, and roles created by people they can see | Same | Same | Same |
| Access profiles | Profiles on roles they can see, and profiles created by people they can see | Same | Same | Same |
| Budgets and rate limits | Only those on a team, business unit, customer, key, or user they can see | Same | Same | Same |
| Projects, API keys, guardrails, MCP servers, Virtual MCPs | Those created by, or shared with, people they can see | Same | Same | Same |
| Agent Gateway agents | Agents created by people they can see, agents that allow every key by default, agents granted to keys they can see, and agents granted through access profiles of people they can see | Same | Same | Same |

Requests made with a group's key stay with the group. A request made with a key owned by a team, business unit, or customer stays visible to that group's scope, even after the person who sent it leaves.

All data sees every row of every table.

## Data without an owner

Some records have no owner: data created before DAC was turned on, or created by background jobs.

* Prompts, API keys, guardrails, access profiles, and projects with no owner are visible to everyone, so turning on DAC doesn't hide your shared library.
* Keys, users, teams, business units, customers, logs, and audit entries with no owner are visible only to All data roles.
* People in no team or business unit are visible only to themselves and to All data roles.
