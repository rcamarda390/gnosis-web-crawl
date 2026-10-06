---
title: "SSO using OIDC: Step 5: Configure Bifrost (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 5: Configure Bifrost (cont. 2)."
relates_to: ["bifrost-enterprise-setting-up-okta-oidc", "bifrost-enterprise-setting-up-okta-oidc-4"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 5: Configure Bifrost (cont. 2).

## Step 5: Configure Bifrost (cont. 2)

    * Use a specific value (e.g. `platform`) to map that exact claim value to a named Bifrost business unit
    * Use `${*}` to extract a substring as the business unit name - e.g. `Bifrost Playground: ${*} BU` matches `Bifrost Playground: Alpha BU` and creates business unit **Alpha**
    * When a rule matches, the resolved business unit is assigned to the user. All matching rules apply, so a user can belong to several business units at once
    * A business unit you assign by hand is never removed by a sync, and one granted from a claim stays even if that claim later stops appearing - remove it by hand or change the mapping

    <Frame caption="Attribute Mapping - configure role, team, and business unit rules based on the claims Okta sends.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/bifrost-attribute-setup.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=8d6420fb675f0e98e0b9ba78438a3638" alt="Bifrost Attribute Mapping screen showing role, team, and business unit mapping rules" width="3024" height="1590" data-path="media/user-provisioning/okta/bifrost-attribute-setup.png" />
    </Frame>

    Click **Next** when done.
  </Step>

  <Step title="Review and enable">
    Review your configuration on the final screen, then click **Enable**.

    <Frame caption="Review your Okta SSO configuration before enabling.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/bifrost-review-oidc.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=da60033414053b9ae258432bc415ac7f" alt="Bifrost Review and Enable screen summarising the Okta OIDC configuration before activation" width="3024" height="1590" data-path="media/user-provisioning/okta/bifrost-review-oidc.png" />
    </Frame>

    <Warning>
      Restart your Bifrost server after enabling for the changes to take effect.
    </Warning>
  </Step>
</Steps>

***

## Optional Next Steps

**Sync users and groups automatically** - SSO alone provisions users on first login. To keep Bifrost in sync with Okta in real time (deactivations, group changes, new users before they log in), set up [SCIM with Okta](./scim).

***

## Troubleshooting

**User is not redirected to Okta** - verify the provider is enabled in Bifrost and the server was restarted after saving. Check that the Issuer URL has no trailing slash and is reachable from your server.

**Login fails with an invalid client error** - the Client ID or Client Secret is incorrect. Regenerate the secret in the Okta app General tab and update Bifrost.

**Roles or teams are not assigned after login** - confirm the claim (e.g. `groups`) is included in the token. Verify the attribute mapping values in Bifrost match exactly what Okta sends.

**Empty email after login** - the `email` scope is not included. Ensure `openid` and `email` are requested, and that the Okta user has a primary email set.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
