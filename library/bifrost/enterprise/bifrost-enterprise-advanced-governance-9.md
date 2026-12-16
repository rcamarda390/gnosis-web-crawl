---
title: "User Provisioning (OIDC + SCIM): claimScimAttributes field (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/advanced-governance.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use User Provisioning (OIDC + SCIM): claimScimAttributes field (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-8.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-10.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/advanced-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use User Provisioning (OIDC + SCIM): claimScimAttributes field (cont. 1).

## claimScimAttributes field (cont. 1)

A role mapping can use attributeType: "group" too, so you can assign a role from group membership alone. "value": "*" works here and matches any group, which is useful as a catch-all giving every SCIM-provisioned group member a baseline role:

```json theme={null}
{
  "attribute": "groups",
  "value": "*",
  "role": "developer",
  "attributeType": "group"
}
```

```json theme={null}
{
  "attribute": "displayName",
  "value": "platform-team",
  "team": "Platform",
  "attributeType": "group"
}
```

A mapping rule then references the claim by its normal attribute name — e.g. { "attribute": "groups", "value": "platform-team", "team": "Platform" } — and Bifrost consults claimScimAttributes["groups"] to know it should match SCIM Group displayName rather than a SCIM User attribute.

If you only use OIDC (no inbound SCIM push), claimScimAttributes has no effect.

## Team and business unit membership

A user can belong to any number of teams and business units at once. Bifrost remembers how each membership was granted — by an admin, by SCIM, or from a sign-in claim — and uses that to decide what a later sync is allowed to change.

| Granted by | How it is added | How it is removed |
| - | - | - |
| An admin | Assigned from the dashboard or the API | By an admin. A sync removes it only if your IdP has taken it over (see below). |
| SCIM | A SCIM user attribute or group push | By SCIM, when the attribute or group no longer points at that team or business unit |
| A sign-in claim | A mapping matching a claim in the user's token | At a later sign-in or session refresh where the attribute is present and no longer matches |

What this means in practice:

* Each sync keeps its own assignments up to date. Memberships the user still matches are kept, and ones they no longer match are removed.
* A missing attribute is not a removal. If a refreshed token leaves out the attribute entirely, Bifrost uses the value it last saw. Only an attribute that is present and no longer matches removes the membership.
* Your IdP takes over matching manual memberships. If an admin added a user to a business unit by hand and a mapping later grants the same one, the membership follows the IdP from then on, including removal.
* Turning SCIM on later is safe. SCIM takes over managing an assignment that came from a claim rather than adding a duplicate.

To view or change memberships from the API, use GET and POST /api/governance/business-units/{id}/users and DELETE /api/governance/business-units/{id}/users/{user_id}. The list response tells you how each member was granted, so you can tell an admin assignment from one your identity provider manages.

## SCIM attribute suggestions

When configuring attribute mappings for SCIM-provisioned users, the following attributes are available from the user payload:

Core attributes — sent by all SCIM-capable providers:

| Attribute | Description |
| - | - |
| userName | The user's unique identifier (usually email) at the provider. |
| displayName | The user's display name. |
| title | Job title. |
| userType | User category (e.g. "Employee", "Contractor"). |

Enterprise extension attributes — sent by most providers via urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:

| Attribute | Description |
| - | - |
| department | Department name. |
| costCenter | Cost center code. |
| organization | Organization name. |
| division | Division name. |
| employeeNumber | Employee ID. |

Custom extension attributes — any additional attributes sent under custom URNs are flattened and made available by their field name for use in mappings.
