---
title: "User Provisioning (OIDC + SCIM): `claimScimAttributes` field"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/user-provisioning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use User Provisioning (OIDC + SCIM): `claimScimAttributes` field."
relates_to: ["bifrost-enterprise-user-provisioning", "bifrost-enterprise-user-provisioning-7", "bifrost-enterprise-user-provisioning-9"]
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/user-provisioning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use User Provisioning (OIDC + SCIM): `claimScimAttributes` field.

## `claimScimAttributes` field

`attribute` in a role/team/business-unit mapping rule is always an **OIDC JWT claim name**, and supports dotted paths into nested objects (e.g. `realm_access.roles`). By default Bifrost also uses that same name to look up the attribute in a SCIM-provisioned user's stored profile (a flat key-value map) — so for standard SCIM attributes (`department`, `title`, `userType`, `costCenter`, etc.) mapping rules work unchanged across both the OIDC and SCIM paths.

`claimScimAttributes` is a separate, top-level config field (a sibling of `attributeTeamMappings` / `attributeBusinessUnitMappings`, not a field on each rule) for the two cases where that default isn't enough:

* **The claim is sourced from a SCIM Group, not a SCIM User attribute** — e.g. your IdP pushes group membership via SCIM rather than embedding group names in the user token.
* **The OIDC claim path differs from the SCIM storage key** — e.g. a custom attribute sent under `profile.jobFunction` in the JWT but stored as `jobFunction` in the SCIM profile.

It maps each claim name to its SCIM source type and lookup key:

```json theme={null}
{
  "claimScimAttributes": {
    "groups": {
      "attributeType": "group",
      "attributeValue": "displayName"
    },
    "profile.jobFunction": {
      "attributeType": "user",
      "attributeValue": "jobFunction"
    }
  }
}
```

| Field | Meaning |
| - | - |
| `attributeType` | `"user"` (default) matches JWT claims or SCIM User resource attributes. `"group"` matches the `displayName` of SCIM Group resources instead — use this when the claim key (e.g. `groups`) corresponds to group membership pushed via SCIM. |
| `attributeValue` | The SCIM lookup key for this claim — a SCIM User attribute key when `attributeType` is `"user"`, or the group match field (typically `displayName`) when `attributeType` is `"group"`. Defaults to the claim name when not set. |

## `claimScimAttributes` field (cont. 1)

A **role** mapping can use `attributeType: "group"` too, so you can assign a role from group membership alone. `"value": "*"` works here and matches any group, which is useful as a catch-all giving every SCIM-provisioned group member a baseline role:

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

A mapping rule then references the claim by its normal `attribute` name — e.g. `{ "attribute": "groups", "value": "platform-team", "team": "Platform" }` — and Bifrost consults `claimScimAttributes["groups"]` to know it should match SCIM Group `displayName` rather than a SCIM User attribute.

If you only use OIDC (no inbound SCIM push), `claimScimAttributes` has no effect.
