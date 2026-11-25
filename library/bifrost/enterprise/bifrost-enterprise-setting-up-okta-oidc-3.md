---
title: "SSO using OIDC: Step 5: Configure Bifrost (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Step 5: Configure Bifrost (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc-2.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Step 5: Configure Bifrost (cont. 1).

## Step 5: Configure Bifrost (cont. 1)

Use the sections below the claim list to map Okta claim values to Bifrost roles, teams, and business units.

Attribute-to-Role Mappings

Map a claim value to a Bifrost role. All matching rules are evaluated. If several rules match, Bifrost picks one using your chosen resolution strategy:

* The role with the most permissions (default)
* The first matching role, by list order (drag rows to set priority)

If no rule matches, no role is assigned and login is denied.

Attribute-to-Team Mappings

Map a claim value to a Bifrost team. All matching rules apply.

* Use a specific value (e.g. engineering) to map that exact claim value to a named Bifrost team
* Use * as the value to sync the claim value directly as the team name
* Use ${*} to extract part of the string - e.g. Bifrost Playground: ${*} Team matches Bifrost Playground: Alpha Team and creates team Alpha

Attribute-to-Business Unit Mappings

Same wildcard support as team mappings.

* Use a specific value (e.g. platform) to map that exact claim value to a named Bifrost business unit
* Use ${*} to extract a substring as the business unit name - e.g. Bifrost Playground: ${*} BU matches Bifrost Playground: Alpha BU and creates business unit Alpha
* When a rule matches, the resolved business unit is assigned to the user. All matching rules apply, so a user can belong to several business units at once
* A business unit you assign by hand stays until you remove it, unless a mapping later grants the same one, in which case it follows your IdP. One granted from a claim is removed at a later sign-in where the attribute is present and no longer matches; a refreshed token that leaves the attribute out entirely doesn't remove it

Bifrost Attribute Mapping screen showing role, team, and business unit mapping rules

Attribute Mapping - configure role, team, and business unit rules based on the claims Okta sends.

Click Next when done.

5. Review and enable

Review your configuration on the final screen, then click Enable.

## Step 5: Configure Bifrost (cont. 2)

Bifrost Review and Enable screen summarising the Okta OIDC configuration before activation

Review your Okta SSO configuration before enabling.

> [!WARNING]
>
> Restart your Bifrost server after enabling for the changes to take effect.

## Optional Next Steps

Sync users and groups automatically - SSO alone provisions users on first login. To keep Bifrost in sync with Okta in real time (deactivations, group changes, new users before they log in), set up [SCIM with Okta](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-scim.md).

## Troubleshooting

User is not redirected to Okta - verify the provider is enabled in Bifrost and the server was restarted after saving. Check that the Issuer URL has no trailing slash and is reachable from your server.

Login fails with an invalid client error - the Client ID or Client Secret is incorrect. Regenerate the secret in the Okta app General tab and update Bifrost.

Roles or teams are not assigned after login - confirm the claim (e.g. groups) is included in the token. Verify the attribute mapping values in Bifrost match exactly what Okta sends.

Empty email after login - the email scope is not included. Ensure openid and email are requested, and that the Okta user has a primary email set.
