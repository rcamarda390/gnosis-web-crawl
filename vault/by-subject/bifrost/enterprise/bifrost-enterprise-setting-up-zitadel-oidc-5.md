---
title: "SSO using OIDC: Step 6: Configure Bifrost (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 6: Configure Bifrost (cont. 2)."
relates_to: ["bifrost-enterprise-setting-up-zitadel-oidc", "bifrost-enterprise-setting-up-zitadel-oidc-4"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 6: Configure Bifrost (cont. 2).

## Step 6: Configure Bifrost (cont. 2)

    * Use a specific value (e.g. `platform`) to map that exact claim value to a named Bifrost business unit
    * Use `${*}` to extract a substring as the business unit name - e.g. `Bifrost Playground: ${*} BU` matches `Bifrost Playground: Alpha BU` and creates business unit **Alpha**
    * When a rule matches, the resolved business unit is assigned to the user. All matching rules apply, so a user can belong to several business units at once
    * A business unit you assign by hand is never removed by a sync, and one granted from a claim stays even if that claim later stops appearing - remove it by hand or change the mapping

    <Frame caption="Attribute Mapping - map urn:zitadel:iam:org:project:roles values to Bifrost roles, and map groups to teams and business units.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-attribute-mapping.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=2a8994c0df54165514491edceca3767a" alt="Bifrost Attribute Mapping screen showing role mappings for urn:zitadel:iam:org:project:roles and team mapping with wildcard for groups" width="2914" height="1676" data-path="media/user-provisioning/zitadel/zitadel-attribute-mapping.png" />
    </Frame>

    Click **Next** when done.
  </Step>

  <Step title="Review and enable">
    Review your full configuration on the final screen - connection details and attribute mappings - then click **Save & Enable**.

## Step 6: Configure Bifrost (cont. 3)

    <Frame caption="Review & Enable - confirm your Zitadel domain, Client ID, and attribute mappings before activating the provider.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-review-enable.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=a4736c4b59f3c2c7fba70b935529b7bf" alt="Bifrost Review and Enable screen showing Zitadel domain, Client ID, role and team attribute mappings summary" width="2914" height="1676" data-path="media/user-provisioning/zitadel/zitadel-review-enable.png" />
    </Frame>

    <Warning>
      Restart your Bifrost server after enabling for the changes to take effect.
    </Warning>
  </Step>
</Steps>

***

## How background sync works

Bifrost uses the service account credentials from this setup to sync users in the background every **24 hours**. During that sync, Bifrost reconciles imported users, role mappings, team mappings, and business-unit mappings from Zitadel.

Every **15 minutes**, Bifrost also refreshes active OIDC sessions. If a session cannot be refreshed, Bifrost checks with Zitadel whether the user is still active; if Zitadel reports the user as inactive, Bifrost decommissions that user locally.

***

## Troubleshooting

**Role claims missing in the token** - enable **Return user roles during authentication** on the project (Step 2) and ensure the user has an active role authorization for the project.

**`invalid audience` when validating the JWT** - check the `audience` field in Bifrost. It must match the `aud` claim issued by Zitadel. Leaving it empty uses the project resource owner as the audience.

**Service account cannot list users** - confirm the service account has **Org User Manager** or **Org Owner Viewer** role in the organization. Regenerate the client secret if you've lost it - the original cannot be retrieved.

**Redirect URI mismatch** - Zitadel requires an exact string match. Check for trailing slashes and `http` vs `https`.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
