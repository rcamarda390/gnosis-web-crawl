---
title: "Teams, Business Units & Customers"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/teams-business-units-customers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Teams, Business Units & Customers."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers-2.md
---

# Teams, Business Units & Customers

> Source: https://docs.getbifrost.ai/enterprise/teams-business-units-customers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Teams, Business Units & Customers.

> Model your organization in Bifrost Enterprise: how customers, business units, teams, and users fit together, who owns which keys, and which budgets every request is charged against.

## Overview

Bifrost Enterprise lets you mirror your organization with three kinds of group, on top of individual users:

* Customers - The top level. A customer is usually a client, a contract, or a cost center you bill against.
* Business units - Groups of people, such as a division or a region (EMEA, Retail Banking).
* Teams - Groups of people who work together (Platform, Data Science).

Each group can hold its own policy and budget, own virtual keys, and decide what its members can see. Together they let you answer questions like "how much did EMEA spend this quarter?", "cap the Platform team at \$5,000 a month", and "Acme's contract ceiling is \$20,000; stop all Acme traffic when it's reached."

Key benefits:

* Spend rolls up - Every request a user makes is charged to their teams, their business units, and the customers above them, so each level sees its true total.
* Shared and individual caps together - Combine a per-person budget with a group budget, and both are enforced.
* Scoped visibility - With [Data Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md), a team lead can be limited to their team's data, or an account manager to their customer's.

## How the hierarchy fits together

```mermaid theme={null}
flowchart TD
    C[Customer<br/>Acme Corp]
    C --> BU[Business unit<br/>EMEA]
    C --> T1[Team<br/>Platform]
    C --> T2[Team<br/>Data Science]
    BU --> U1[Users]
    T1 --> U2[Users]
    T2 --> U3[Users]
```

* A team or business unit can be part of several customers, and a customer can have any number of teams and business units.
* Users belong to teams and business units, as many as they need. A user can be on Platform and Data Science and in EMEA at the same time.
* Users reach customers through their teams and business units. There is no direct user-to-customer membership. A user's customers are the customers of every team and business unit they are in.

| | Belongs to | Members | Can own keys | Can hold an access profile |
| - | - | - | - | - |
| Customer | - | Teams and business units | Yes | Yes |
| Business unit | Any number of customers | Users | Yes | Yes |
| Team | Any number of customers | Users | Yes | Yes |
| User | Any number of teams and business units | - | Yes | Yes (several) |

## Access profile

The recommended way to give a team, business unit, or customer a policy and budget is to attach an [access profile](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md). The profile sets which providers and models the group can use, its budgets and rate limits (overall, per provider, and per model), and its MCP tool access. It is one shared pool for everyone under the group.

Groups created before access profiles may instead have legacy budgets and a rate limit of their own. A group has either a profile or legacy limits, never both. From the group's detail sheet, Migrate to access profile moves legacy limits onto a profile and carries current spend across.

| | With an access profile | Legacy limits |
| - | - | - |
| Providers and models allowed | Yes | No, limits only |
| Budgets | Several (overall, per provider, per model) | Teams and customers: several. Business units: one |
| Rate limits | Overall and per provider | One |
| MCP tool access | Yes | No |
| Calendar alignment | Yes | Teams and customers |
