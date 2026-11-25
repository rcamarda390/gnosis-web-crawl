---
title: "SSO using OIDC: Step 4: Configure Bifrost (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Step 4: Configure Bifrost (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-auth0-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-auth0-oidc-2.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Step 4: Configure Bifrost (cont. 1).

## Step 4: Configure Bifrost (cont. 1)

* Use a specific value (e.g. engineering) to map that exact claim value to a named Bifrost team
* Use * as the value to sync the claim value directly as the team name
* Use ${*} to extract part of the string - e.g. Bifrost Playground: ${*} Team matches Bifrost Playground: Alpha Team and creates team Alpha

Attribute-to-Business Unit Mappings

Same wildcard support as team mappings.

* Use a specific value (e.g. platform) to map that exact claim value to a named Bifrost business unit
* Use ${*} to extract a substring as the business unit name - e.g. Bifrost Playground: ${*} BU matches Bifrost Playground: Alpha BU and creates business unit Alpha
* When a rule matches, the resolved business unit is assigned to the user. All matching rules apply, so a user can belong to several business units at once
* A business unit you assign by hand stays until you remove it, unless a mapping later grants the same one, in which case it follows your IdP. One granted from a claim is removed at a later sign-in where the attribute is present and no longer matches; a refreshed token that leaves the attribute out entirely doesn't remove it

Bifrost Attribute Mapping screen showing role mappings (roles = Engineering → Admin, roles = Marketing → Viewer) and team mapping with wildcard

Attribute Mapping - map the roles claim values from Auth0 to Bifrost roles, and optionally map groups to teams and business units.

Click Next when done.

5. Review and enable

Review your full configuration on the final screen - connection details, attribute mappings, and SCIM provisioning status - then click Save & Enable.

Bifrost Review and Enable screen showing Auth0 domain, Client ID, and attribute mappings summary

Review & Enable - confirm your Auth0 connection details and attribute mappings before activating the provider.

> [!WARNING]
>
> Restart your Bifrost server after enabling for the changes to take effect.

## Troubleshooting

User is not redirected to Auth0 - verify the provider is enabled in Bifrost and the server was restarted after saving. Confirm the Auth0 Domain has no trailing slash in the Bifrost config.

Callback URL mismatch - the redirect URI in Bifrost must exactly match one of the Allowed Callback URLs in Auth0. Check for protocol, trailing slash, and path differences.

roles claim not appearing in Discover Claims - confirm the Post Login Action is deployed (not just saved as draft) and is connected to the Login flow. Open the Action editor and click Deploy if the status shows Draft.

Roles not assigned after login - confirm the user has an Auth0 role assigned under User Management → Users → Roles tab. Only roles from Auth0's built-in role system are populated by the action code above - custom claims from other sources need a modified action.

invalid_token or audience mismatch - leave the Audience field blank in Bifrost, or set it to match the aud claim in the JWT (typically the Auth0 Client ID).
