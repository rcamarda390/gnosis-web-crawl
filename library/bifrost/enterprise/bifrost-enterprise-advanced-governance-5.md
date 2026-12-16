---
title: "User Provisioning (OIDC + SCIM): Managing project rules through the API"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/advanced-governance.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use User Provisioning (OIDC + SCIM): Managing project rules through the API."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-6.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/advanced-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use User Provisioning (OIDC + SCIM): Managing project rules through the API.

## Managing project rules through the API

Project rules (attributeProjectMappings) can also be read and replaced on their own, without sending the whole provider config back:

* [GET /api/scim/providers/{name}/attribute-mappings/project](https://docs.getbifrost.ai/api-reference/projects/get-identity-provider-project-rules) returns the rules, each with its project's id and current name.
* [PUT /api/scim/providers/{name}/attribute-mappings/project](https://docs.getbifrost.ai/api-reference/projects/replace-identity-provider-project-rules) with { "rules": [...] } replaces them and leaves every other provider setting alone. Name a project by projectId, by project (matched ignoring case), or both; when both are sent, the id wins.

Rules are stored the same way a provider config save stores them: a rule naming a project that does not exist is not saved, and the response lists it under skipped_mappings. With SCIM Provisioning on, each rule's attribute must already be declared in claimScimAttributes, which says whether the claim arrives as a user attribute or a group; otherwise the request is refused with 400 and nothing is saved. Memberships change at each SCIM push, when you run a reconcile, and at each user's next sign-in unless claimsSyncMode is scim, which ignores sign-in claims.

## Environment variable support

Fields marked env.\* supported accept "env.VAR_NAME" in addition to a literal value — Bifrost resolves the variable from the process environment at startup. Attribute mapping arrays are always plain JSON (they cannot reference env vars).

## Okta

| Field | JSON key | Required | env.\* supported | Notes |
| - | - | - | - | - |
| Issuer URL | issuerUrl | Yes | Yes | Org server: https://domain.okta.com; Custom: …/oauth2/default |
| Client ID | clientId | Yes | Yes | Application Client ID |
| Client Secret | clientSecret | No | Yes | Required for token revocation |
| API Token | apiToken | No | Yes | Required for bulk user sync, team sync, and 24-hour Okta background reconciliation |
| Audience | audience | No | Yes | Only applies to Custom Authorization Server |
| Team IDs field | teamIdsField | No | Yes | JWT claim for group IDs (default: "groups") |
| Role mappings | attributeRoleMappings | No | Plain only | Array of { attribute, value, role } objects |
| Team mappings | attributeTeamMappings | No | Plain only | Array of { attribute, value, team, attributeType, attributeValue } objects |
| Business unit mappings | attributeBusinessUnitMappings | No | Plain only | Array of { attribute, value, businessUnit, attributeType, attributeValue } objects |
| Access profile mappings | attributeAccessProfileMappings | No | Plain only | Array of { attribute, value, accessProfile } objects. One rule per profile; all matching rules apply. |
| Claim SCIM attributes | claimScimAttributes | No | Plain only | Map of claim name -> { attributeType, attributeValue } |
