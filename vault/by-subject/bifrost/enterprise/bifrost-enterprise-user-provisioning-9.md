---
title: "User Provisioning (OIDC + SCIM): Business unit membership"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/user-provisioning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use User Provisioning (OIDC + SCIM): Business unit membership."
relates_to: ["bifrost-enterprise-user-provisioning", "bifrost-enterprise-user-provisioning-8", "bifrost-enterprise-user-provisioning-10"]
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/user-provisioning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use User Provisioning (OIDC + SCIM): Business unit membership.

## Business unit membership

A user can belong to any number of business units at once. Bifrost remembers how each membership was granted — by an admin, by SCIM, or from an OIDC claim — and uses that to decide what a later sync is allowed to change, so one source never quietly undoes another's work.

| Granted by | How it is added | How it is removed |
| - | - | - |
| An admin | Assigned from the dashboard or the API | By an admin. A sync never removes it. |
| SCIM | A SCIM user attribute or group push | By SCIM, when the attribute or group no longer points at that business unit |
| An OIDC claim | A business unit mapping matching a claim in the user's token | By an admin, or by changing the mapping — see below |

What this means in practice:

* **SCIM keeps its own assignments up to date.** Each push re-checks them: units the user still matches are added or kept, and ones they no longer match are removed.
* **Claim-based assignments are only ever added, never withdrawn automatically.** If a user's token stops carrying the attribute that granted a business unit, they keep it. This is deliberate — a single token missing an attribute should not silently remove someone's access. Remove it by changing the mapping or removing the membership yourself.
* **Turning SCIM on later is safe.** SCIM takes over managing an assignment that came from a claim rather than adding a duplicate.

To view or change memberships from the API, use `GET` and `POST /api/governance/business-units/{id}/users` and `DELETE /api/governance/business-units/{id}/users/{user_id}`. The list response tells you how each member was granted, so you can tell an admin assignment from one your identity provider manages.

## SCIM attribute suggestions

When configuring attribute mappings for SCIM-provisioned users, the following attributes are available from the user payload:

**Core attributes** — sent by all SCIM-capable providers:

| Attribute | Description |
| - | - |
| `userName` | The user's unique identifier (usually email) at the provider. |
| `displayName` | The user's display name. |
| `title` | Job title. |
| `userType` | User category (e.g. `"Employee"`, `"Contractor"`). |

**Enterprise extension attributes** — sent by most providers via `urn:ietf:params:scim:schemas:extension:enterprise:2.0:User`:

| Attribute | Description |
| - | - |
| `department` | Department name. |
| `costCenter` | Cost center code. |
| `organization` | Organization name. |
| `division` | Division name. |
| `employeeNumber` | Employee ID. |

**Custom extension attributes** — any additional attributes sent under custom URNs are flattened and made available by their field name for use in mappings.

***

## Inbound SCIM 2.0 provisioning

Bifrost exposes a SCIM 2.0 endpoint that identity providers can use to push user and group changes in real time, without waiting for the next 24-hour reconciliation cycle.

### Base URL

```
https://<your-bifrost-host>/scim/v2
```

### Authentication

All SCIM requests must include a bearer token:

```
Authorization: Bearer <provisioning-token>
```

The provisioning token is generated per SCIM provider and can be rotated from the Bifrost dashboard under **Governance → User Provisioning → SCIM Settings**.

### How SCIM writes trigger governance updates

Every SCIM create, replace, or patch immediately re-evaluates the user's `attributeRoleMappings`, `attributeTeamMappings`, `attributeBusinessUnitMappings`, and `attributeAccessProfileMappings` against the current SCIM attributes. Changes to role, team, business unit, or access profile assignments are committed to the database and broadcast to all cluster nodes before the SCIM response is returned.

Only SCIM-managed memberships are affected — any manually assigned teams or roles are preserved.

***
