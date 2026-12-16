---
title: "User Provisioning (OIDC + SCIM): Access profile mappings"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/advanced-governance.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use User Provisioning (OIDC + SCIM): Access profile mappings."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-7.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-9.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/advanced-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use User Provisioning (OIDC + SCIM): Access profile mappings.

## Access profile mappings

attributeAccessProfileMappings grant [access profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) from claim values, using the same rule shape as team and business unit mappings:

```json theme={null}
{
  "attribute": "department",
  "value": "Engineering",
  "accessProfile": "Engineering Baseline"
}
```

Every matching rule applies. A user matching three rules holds all three profiles at once, and what they can reach is the sum of what each grants. A rule never replaces a profile granted by another rule, or one you assigned by hand — it only adds. See [Multiple profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) for how a user's profiles behave once they hold several.

Write one rule per profile. To grant two profiles from the same claim value, write two rules with the same attribute and value and different accessProfile names. In the dashboard you do this in one row by picking several profiles; config.json stores them as separate rules, so the file will have more entries than the screen shows.

Every sync re-checks these rules. A profile the user still matches is left alone, keeping its budget and accumulated usage; newly matched profiles are added, and ones they no longer match are removed. Profiles they hold through their role are not affected. If an admin assigned the same profile by hand, the mapping takes it over, and from then on it is removed when the user stops matching. A profile granted this way cannot be detached from the user directly — change the mapping or the underlying attribute instead.

## claimScimAttributes field

attribute in a role/team/business-unit mapping rule is always an OIDC JWT claim name, and supports dotted paths into nested objects (e.g. realm_access.roles). By default Bifrost also uses that same name to look up the attribute in a SCIM-provisioned user's stored profile (a flat key-value map) — so for standard SCIM attributes (department, title, userType, costCenter, etc.) mapping rules work unchanged across both the OIDC and SCIM paths.

claimScimAttributes is a separate, top-level config field (a sibling of attributeTeamMappings / attributeBusinessUnitMappings, not a field on each rule) for the two cases where that default isn't enough:

* The claim is sourced from a SCIM Group, not a SCIM User attribute — e.g. your IdP pushes group membership via SCIM rather than embedding group names in the user token.
* The OIDC claim path differs from the SCIM storage key — e.g. a custom attribute sent under profile.jobFunction in the JWT but stored as jobFunction in the SCIM profile.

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
| attributeType | "user" (default) matches JWT claims or SCIM User resource attributes. "group" matches the displayName of SCIM Group resources instead — use this when the claim key (e.g. groups) corresponds to group membership pushed via SCIM. |
| attributeValue | The SCIM lookup key for this claim — a SCIM User attribute key when attributeType is "user", or the group match field (typically displayName) when attributeType is "group". Defaults to the claim name when not set. |
