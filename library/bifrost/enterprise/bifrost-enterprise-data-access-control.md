---
title: "Data Access Control (DAC)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/data-access-control.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Data Access Control (DAC)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control-2.md
---

# Data Access Control (DAC)

> Source: https://docs.getbifrost.ai/enterprise/data-access-control.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Data Access Control (DAC).

> Decide which users, teams, business units, customers, keys, logs, and dashboards each person can see, based on their role and where they sit in your organization.

## Overview

Data Access Control (DAC) decides which data each person can see and act on in Bifrost Enterprise. It works together with role-based access control:

* [RBAC](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) decides what a person can do: view logs, create virtual keys, edit teams.
* DAC decides which records those actions apply to: only their own, their team's, their business unit's, their customer's, or everything.

A team lead with permission to view logs sees their team's requests. An account manager sees everything under their customer. An admin sees the whole workspace.

Key benefits:

* Least-privilege visibility - People see the data for the part of the organization they work in, and nothing else.
* Follows your org chart - Visibility comes from team and business unit membership, so it stays right as people move, including when membership is synced from your identity provider.
* Covers logs and dashboards - Request logs, MCP logs, and analytics are scoped the same way as keys and users.
* Inference-aware - Inference requests authenticated with a virtual key are scoped to the virtual key's owner, so per-key calls behave consistently with dashboard sessions.

> [!NOTE]
>
> DAC is set on the role, not on individual users. Everyone holding a role gets the same scope, expanded over their own teams, business
> units, and customers.

## The scopes

Every role has a data access scope:

| Scope | Shown in the dashboard as | Who sees what |
| - | - | - |
|  Own data | Show own data only | Only the person's own data: their keys, their requests, their profile. |
|  Team data | Show team data | Their own data, plus everything belonging to the teams they are on. |
|  Business unit data | Show business unit data | Their own data, plus everything belonging to the business units they are in. |
|  Customer data | Show customer data | Their own data, plus everything under the customers they reach through their teams and business units: every team and business unit of those customers, and all their members. |
|  All data | Show all data | Everything in the workspace. |

Team data, business unit data, and customer data are separate scopes, not steps on a ladder. Business unit data does not include the person's team data, and customer data only includes teams and business units that belong to a customer. Pick the scope that matches how the role works.

A person in several teams, business units, or customers sees all of them combined.

### Per-resource overrides

A role can set a different scope for individual kinds of data. For example, a support role can be Team data by default but All data for prompts, so everyone shares one prompt library while keys and logs stay team-only.

## How a person's scope is worked out

1. Their role sets the scope, and any override for the kind of data being viewed.
2. Their memberships decide what the scope covers:
   * Teams - the teams they are a member of.
   * Business units - the business units they are a member of.
   * Customers - the customers linked to those teams and business units. Users are never members of a customer directly.
3. Changes apply quickly. When someone joins or leaves a team, or their role changes, their visibility updates across the cluster within moments, and in at most a few minutes.

There are no team "managers" or business unit "owners" with extra visibility. Everyone with the same role and the same memberships sees the same data.
