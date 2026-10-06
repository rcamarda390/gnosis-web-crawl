---
title: "User Provisioning (OIDC + SCIM): Configuring from the dashboard"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/user-provisioning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use User Provisioning (OIDC + SCIM): Configuring from the dashboard."
relates_to: ["bifrost-enterprise-user-provisioning", "bifrost-enterprise-user-provisioning-6", "bifrost-enterprise-user-provisioning-8"]
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/user-provisioning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use User Provisioning (OIDC + SCIM): Configuring from the dashboard.

## Configuring from the dashboard

1. Navigate to **Governance → User Provisioning** in the Bifrost dashboard.
2. Select your identity provider from the **OIDC Provider** dropdown.
3. Fill in the provider-specific fields. Required fields are marked and validated on **Verify**.

<Frame>
  <img src="https://mintcdn.com/bifrost/DI7XIVV33XNLaXJJ/media/user-provisioning/scim-provider-select.png?fit=max&auto=format&n=DI7XIVV33XNLaXJJ&q=85&s=dfa263e53c6c72f48ac297064ea923c3" alt="Selecting an OIDC provider in the Bifrost dashboard" width="3454" height="2250" data-path="media/user-provisioning/scim-provider-select.png" />
</Frame>

4. Click **Verify** to test credentials end-to-end. Bifrost will reach the provider's JWKS / directory endpoint and report any failures.
5. Configure **Attribute → Role / Team / Business Unit / Access Profile** mappings as needed.
6. Toggle **Enabled** and click **Save Configuration**.

<Warning>
  After enabling a new provider, the next dashboard load redirects to your IdP for login. Test in an incognito window first to avoid being locked out of your current session.
</Warning>

***

## Attribute mappings

Attribute mappings let you translate claim values into Bifrost roles, teams, or business units without forcing your IdP admins to restructure claim names.

<Frame>
  <img src="https://mintcdn.com/bifrost/DI7XIVV33XNLaXJJ/media/user-provisioning/scim-attribute-mapping.png?fit=max&auto=format&n=DI7XIVV33XNLaXJJ&q=85&s=a0c102219fe68fe4ec95575c179e9f89" alt="Preview of users matching an import filter" width="2978" height="1770" data-path="media/user-provisioning/scim-attribute-mapping.png" />
</Frame>

Each mapping is an ordered rule:

```json theme={null}
{
  "attribute": "department",
  "value": "Engineering",
  "role": "developer"
}
```

Rules are evaluated top-to-bottom:

* **Role mappings** — first match wins, because a user holds exactly one role. Set a fallback with `"value": "*"` at the end.
* **Team mappings**, **business unit mappings**, and **access profile mappings** — all matching rules apply, so a user with `department=Platform` and `group=sre` can be placed on multiple teams, business units, and access profiles at once.

Claim values can be strings, arrays, or nested objects — Bifrost resolves dotted paths (e.g., `realm_access.roles`).

## Access profile mappings

`attributeAccessProfileMappings` grant [access profiles](/enterprise/access-profiles) from claim values, using the same rule shape as team and business unit mappings:

```json theme={null}
{
  "attribute": "department",
  "value": "Engineering",
  "accessProfile": "Engineering Baseline"
}
```

**Every matching rule applies.** A user matching three rules holds all three profiles at once, and what they can reach is the sum of what each grants. A rule never replaces a profile granted by another rule, or one you assigned by hand — it only adds. See [Multiple profiles per user](/enterprise/access-profiles#multiple-profiles-per-user) for how a user's profiles behave once they hold several.

Write one rule per profile. To grant two profiles from the same claim value, write two rules with the same `attribute` and `value` and different `accessProfile` names. In the dashboard you do this in one row by picking several profiles; `config.json` stores them as separate rules, so the file will have more entries than the screen shows.

Every sync re-checks these rules. A profile the user still matches is left alone, keeping its budget and accumulated usage; newly matched profiles are added, and ones they no longer match are removed. Profiles they hold by hand or through their role are never affected. A profile granted this way cannot be detached from the user directly — change the mapping or the underlying attribute instead.

## `attributeType` field

Mappings have an optional `attributeType` field:
