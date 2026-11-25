---
title: "Access Profiles: Profiles on teams, business units, and customers"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Access Profiles: Profiles on teams, business units, and customers."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-4.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Profiles: Profiles on teams, business units, and customers.

## Profiles on teams, business units, and customers

A team, business unit, or customer can hold one profile. It acts as the group's policy and its shared budget.

### What attaching does

When you attach a profile to a team, business unit, or customer:

1. Entity copy - Bifrost copies the profile to the entity once. Its budgets and rate limits form one shared pool, and every member's requests count toward it.
2. Virtual keys - The entity's keys stay owned by the entity. Because the entity now holds a profile, every key it owns is governed by that profile and locked: the profile's providers, budgets, limits, and MCP access replace the key's own.
3. Members - Members are covered from their next request, and stop being covered as soon as they leave. No copies are made for them and no keys are issued to them.

An entity uses either an access profile or its own legacy budgets and rate limit, never both. If the entity already has its own limits, Bifrost asks you to migrate them first.

### What members can access

A profile on a group only ever adds access. Members can use anything the group's profile allows, in addition to what their own profiles allow. A member who holds no profile of their own is still allowed what their team, business unit, or customer allows.

Profiles reach users through the organization hierarchy:

* A user is covered by the profiles of every team and every business unit they belong to.
* A user is also covered by the profile of every customer those teams and business units belong to. A customer reached through both a team and a business unit counts once.

See [Teams, Business Units & Customers](by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers.md) for how the hierarchy fits together.

## Multiple profiles: what a user can do and who pays

A user often answers to several profiles at once: some of their own, plus the profiles of their teams, business units, and customers. They are never merged into one blended policy. Instead, two rules apply.

## Rule 1: access adds up

The user can use any provider and model that any of the profiles they answer to allows. Adding a profile can only widen access. To narrow access, remove a profile or tighten it. A user who is allowed nothing by any profile is refused.

## Rule 2: one personal profile pays, and every group profile is charged

For each request, Bifrost charges two kinds of budget:

1. One of the user's own profiles pays. Bifrost looks only at the user's own profiles that allow the requested model and still have budget and rate limit left, then picks one. Only that profile's budgets move. The user's other personal profiles are not touched.
2. Every team, business unit, and customer profile the user answers to is charged. These are charged on every request the user makes, whichever profile allowed the model. A group profile's provider budget is charged when it has a budget for the provider being used, and its per-model budget when it has one for that model.

If none of the user's own profiles allows the model, or all of the ones that allow it are out of budget, the request is paid for by the group profiles alone.

A request goes through only if every charged budget and rate limit has room. A spent team budget therefore blocks the team's members even when their personal budget has money left.
