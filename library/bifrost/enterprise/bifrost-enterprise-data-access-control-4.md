---
title: "Data Access Control (DAC): Examples"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/data-access-control.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Data Access Control (DAC): Examples."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control-3.md
---

# Data Access Control (DAC)

> Source: https://docs.getbifrost.ai/enterprise/data-access-control.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Data Access Control (DAC): Examples.

## Examples

### Team leads see only their team

Create a Team Lead role with Logs, Virtual Keys, and Users View permissions and Team data scope. Each lead sees their team's members, keys, and requests, and nothing from other teams.

### Account managers see their customer

Create an Account Manager role with Customer data scope. Link each customer's teams and business units to it. Account managers on any of Acme's teams see everything under Acme: every team, every business unit, every member, and all of Acme's traffic.

### A regional finance view

Create a Regional Finance role with Business unit data scope and Logs View. Members of the EMEA business unit see EMEA's spend and requests in the dashboards, without seeing other regions.

### A shared prompt library

Give a role Team data by default and an override of All data for prompts. Everyone shares one prompt library while keys and logs stay team-only.

## Next steps

* [RBAC](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) - The permissions that DAC scopes.
* [Teams, Business Units & Customers](by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers.md) - The memberships DAC is based on.
* [How Identity Sync Works](by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md) - Keep roles and memberships in sync with your identity provider.
* [Audit Logs](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) - Audit entries are scoped the same way.
