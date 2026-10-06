---
title: "User Provisioning (OIDC + SCIM): Background lifecycle reconciliation"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/user-provisioning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use User Provisioning (OIDC + SCIM): Background lifecycle reconciliation."
relates_to: ["bifrost-enterprise-user-provisioning", "bifrost-enterprise-user-provisioning-3", "bifrost-enterprise-user-provisioning-5"]
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/user-provisioning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use User Provisioning (OIDC + SCIM): Background lifecycle reconciliation.

## Background lifecycle reconciliation

Bifrost's lifecycle model combines source-side reconciliation, OIDC session validation, and real-time SCIM push.

Every **15 minutes**, Bifrost refreshes active OIDC sessions. If a session cannot be refreshed, Bifrost checks with the OIDC server whether the user is still active; if the provider reports the user is inactive, Bifrost decommissions that user locally.

After users are imported, Bifrost also uses the configured provider credentials to sync with the IdP in the background every **24 hours**. That sync updates mapped roles, teams, business units, and access profiles, and decommissions imported users that are disabled, unassigned, or no longer present in the provider source set.

When an IdP SCIM connector is configured, user deactivation and deletion are also handled immediately as the IdP pushes changes.

***

## Configuration reference

All providers share the same outer config shape in `config.json`:

```json theme={null}
{
  "scim_config": {
    "enabled": true,
    "provider": "okta | entra | zitadel | keycloak | google | sailpoint",
    "config": {
      "...": "provider-specific fields - see each IdP guide"
    },
    "trusted_networks": [{ "cidr": "10.20.0.0/16", "description": "On-prem Keycloak" }]
  }
}
```

`trusted_networks` is the private IP/CIDR allowlist the SSRF guard consults before outbound discovery calls, so a self-hosted IdP on an internal network is reachable - see [Generic OIDC](/enterprise/setting-up-generic-oidc/oidc) for when you need it. Entries are `{ cidr, description }`; a bare IP is a single host and hostnames are rejected. Declaring the key makes `config.json` own the whole list (an explicit `[]` clears ranges added from the dashboard); omit it to leave them untouched.

Shared fields across providers:

## Configuration reference (cont. 1)

| Field | Required | Description |
| - | - | - |
| `clientId` | Yes | OAuth client ID from the identity provider. |
| `clientSecret` | Usually | Client secret. Required for confidential clients and (where applicable) token revocation. |
| `audience` | Optional | JWT audience to validate against. Defaults vary per provider. |
| `attributeRoleMappings` | Optional | Ordered list of `{ attribute, value, role }` rules evaluated top-to-bottom. |
| `attributeTeamMappings` | Optional | List of `{ attribute, value, team }` rules (all matches apply). |
| `attributeBusinessUnitMappings` | Optional | List of `{ attribute, value, businessUnit }` rules (all matches apply). |
| `attributeAccessProfileMappings` | Optional | List of `{ attribute, value, accessProfile }` rules. First matching rule (declaration order) wins - a user holds a single access profile, so this is not an all-matches-apply list like team/BU mappings. |
| `claimScimAttributes` | Optional | Map of claim name -> `{ attributeType, attributeValue }`, defining per-claim SCIM interpretation. See [`claimScimAttributes`](#claimscimattributes-field). |

Provider-specific fields (domain, tenant ID, server URL, service-account credentials) are documented in each IdP's setup guide.

<Note>
  Changing `scim_config` at runtime through the UI is applied after saving. For file-based configuration, restart the Bifrost server to pick up changes.
</Note>

***

## Environment variable support

Fields marked **env.\* supported** accept `"env.VAR_NAME"` in addition to a literal value — Bifrost resolves the variable from the process environment at startup. Attribute mapping arrays are always plain JSON (they cannot reference env vars).
