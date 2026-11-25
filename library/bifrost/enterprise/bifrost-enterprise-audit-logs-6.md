---
title: "Audit Logs: Teams, customers, business units and projects"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Audit Logs: Teams, customers, business units and projects."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-5.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-7.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Audit Logs: Teams, customers, business units and projects.

## Teams, customers, business units and projects

| Event | What it means and when it occurs |
| - | - |
| team.created | A team is created. |
| team.updated | A team's settings or budget change, or a member is added or removed. |
| team.deleted | A team is deleted. |
| team.customer_attached | A team is placed under a customer. |
| team.customer_detached | A team is removed from its customer. |
| customer.created | A customer is created. |
| customer.updated | A customer's settings or budget change. |
| customer.deleted | A customer is deleted. |
| business_unit.created | A business unit is created. |
| business_unit.updated | A business unit's name or settings change. |
| business_unit.deleted | A business unit is deleted. |
| business_unit.governance_updated | A business unit's budget or rate limits are set, changed or removed. |
| business_unit.user_added | A user is added to a business unit. |
| business_unit.user_removed | A user is removed from a business unit. |
| business_unit.customer_attached | A customer is placed under a business unit. |
| business_unit.customer_detached | A customer is removed from a business unit. |
| project.created | A project is created. |
| project.updated | A project's settings change. |
| project.deleted | A project is deleted. |
| project.member_updated | A project member is added or removed, or their project role changes. |
| budget_request.created | A user asks for more budget. |
| budget_request.approved | An admin approves a budget request and the new limit applies. |
| budget_request.denied | An admin denies a budget request. |
| budget_request.cancelled | The requester withdraws a pending budget request. |

## Users, roles and access profiles

| Event | What it means and when it occurs |
| - | - |
| user.created | A user is created by an admin, or provisioned on their first sign-in. |
| user.deleted | A user is deleted. |
| user.role_assigned | A user is given a different role. Severity high. |
| user.teams_updated | The set of teams a user belongs to changes. |
| user.access_profile_detached | An access profile is detached from a user. |
| user.budget_override_updated | A budget override is set on a user's copy of an access profile. |
| user.budget_override_removed | A user's budget override is cleared. |
| user.view_as_started | An admin starts viewing the dashboard as this user. See [View as User](by-subject/bifrost/enterprise/bifrost-enterprise-view-as-user.md). |
| user.role_synced | System event. A user's role is updated from the identity provider's claims. Severity high. |
| user.status_reconciled | System event. Users no longer active in the identity provider are deprovisioned. Severity high. |
| role.created | A custom role is created. |
| role.updated | A role's name or description changes. |
| role.deleted | A role is deleted. |
| role.permissions_updated | The permissions granted by a role change. Severity high. |
| role.profile_applied | System event. A job applies an access profile to every user with a role. |
| role.profile_revoked | System event. A job removes an access profile from every user with a role. |
| api_key.created | An admin API key is created. Severity high. |
| api_key.updated | An API key's name, scopes or expiry change. Severity high. |
| api_key.deleted | An API key is revoked. |
| access_profile.created | An access profile is created. |
| access_profile.updated | An access profile's limits, models or settings change. |
| access_profile.deleted | An access profile is deleted. |
| access_profile.cloned | A new access profile is created as a copy of an existing one. |
| access_profile.role_attached | An access profile is linked to a role, so users with that role get it. |
