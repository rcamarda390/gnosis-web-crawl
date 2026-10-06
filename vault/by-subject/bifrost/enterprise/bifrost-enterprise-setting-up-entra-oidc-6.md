---
title: "SSO using OIDC: Step 9: Configure Bifrost (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 9: Configure Bifrost (cont. 2)."
relates_to: ["bifrost-enterprise-setting-up-entra-oidc", "bifrost-enterprise-setting-up-entra-oidc-5"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 9: Configure Bifrost (cont. 2).

## Step 9: Configure Bifrost (cont. 2)

    * Use a specific value (e.g. `platform`) to map that exact claim value to a named Bifrost business unit
    * Use `${*}` to extract a substring as the business unit name
    * When a rule matches, the resolved business unit is assigned to the user. All matching rules apply, so a user can belong to several business units at once

    <Frame caption="Attribute Mapping - configure role, team, and business unit rules based on the claims Entra sends.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/bifrost-attribute-setup.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=9f5b631ce362bcfa3c739d02607cf86e" alt="Bifrost Attribute Mapping screen showing role, team, and business unit mapping rules" width="2912" height="1664" data-path="media/user-provisioning/entra/bifrost-attribute-setup.png" />
    </Frame>

    <Note>
      Setting a value to `*` maps the claim value directly as the entity name. Value comparisons are case-insensitive.
    </Note>

    Click **Next** when done.
  </Step>

  <Step title="Review and enable">
    Review your configuration on the final screen, then click **Enable**.

    <Warning>
      Restart your Bifrost server after enabling for the changes to take effect.
    </Warning>
  </Step>
</Steps>

***

## How background sync works

Bifrost uses the app credentials from this setup to sync users in the background every **24 hours**. During that sync, Bifrost reconciles imported users, role mappings, team mappings, and business-unit mappings from Entra.

Every **15 minutes**, Bifrost also refreshes active OIDC sessions. If a session cannot be refreshed, Bifrost checks with Entra whether the user is still active; if Entra reports the user as inactive, Bifrost decommissions that user locally.

***

## Optional next steps

**Sync users and groups in real time** - OIDC alone provisions users on first login. To keep Bifrost in sync with Entra as users are created, deactivated, or moved between groups, set up [SCIM with Entra](./scim).

***

## Troubleshooting

**User is not redirected to Microsoft login** - verify the provider is enabled in Bifrost and the server was restarted after saving. Check that the Tenant ID and Client ID are correct.

**`AADSTS50011: The reply URL does not match`** - verify both redirect URIs in **Authentication** (Step 1) exactly match your Bifrost URLs. Check for trailing slashes or http vs https mismatches.

**`AADSTS7000215: Invalid client secret`** - regenerate the client secret in Azure and ensure you are copying the secret **Value**, not the secret ID. Check for leading/trailing whitespace.

**`Claim "roles" is not present in the token`** - the user signed in but Entra did not emit a `roles` claim. Common causes:

* User isn't assigned a role at the Enterprise Application level - edit the assignment in Step 9 and select a role
* Role assignment is via a group that isn't itself assigned to the app - the group must appear in Users and groups with a role selected
* Optional `roles` claim is missing from the manifest - confirm Step 6 includes `roles` under `optionalClaims.idToken` (see the Note at the bottom of Step 6)
* Sign out and back in to clear the cached token

**Bulk user sync assigns Viewer instead of the mapped role** - confirm the user has an app role assigned in Entra, and that `Application.Read.All` and `AppRoleAssignment.ReadWrite.All` are granted with admin consent (Step 5). Server logs will contain `[ENTRA-ROLES] failed to fetch app role catalog: ... 403` if the permission is missing.

**Token validation errors** - ensure the Tenant ID matches your Azure directory, the Client ID is correct, and the app registration is in the same tenant as your users.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
