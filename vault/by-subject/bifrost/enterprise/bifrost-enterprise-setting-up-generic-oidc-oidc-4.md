---
title: "SSO using OIDC: Step 5: Configure Bifrost (cont. 4)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 5: Configure Bifrost (cont. 4)."
relates_to: ["bifrost-enterprise-setting-up-generic-oidc-oidc", "bifrost-enterprise-setting-up-generic-oidc-oidc-3"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 5: Configure Bifrost (cont. 4).

## Step 5: Configure Bifrost (cont. 4)

  <Step title="Review and enable">
    Review your full configuration - connection details, attribute mappings, and SCIM status - then click **Save & Enable**.

    <Frame caption="Review & Enable - confirm your connection and mappings before activating the provider.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/generic-oidc/bifrost-review-enable.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=bed2e10fbd2f4ab89d5b8711d1ddfedb" alt="Bifrost Review and Enable screen showing Generic OIDC Provider connection details and configured attribute mappings" width="2912" height="1664" data-path="media/user-provisioning/generic-oidc/bifrost-review-enable.png" />
    </Frame>

    <Warning>
      Restart your Bifrost server after enabling for the changes to take effect.
    </Warning>
  </Step>
</Steps>

***

## How background sync works

Bifrost refreshes active OIDC sessions every **15 minutes**. If a session cannot be refreshed, Bifrost checks with your IdP whether the user is still active; if the IdP reports the user as inactive, Bifrost decommissions that user locally.

For providers that support it, see [SCIM with Generic OIDC](./scim) to enable real-time user and group provisioning.

***

## Troubleshooting

**User is not redirected to the IdP** - verify the provider is enabled in Bifrost and the server was restarted after saving. Confirm the Issuer URL has no trailing slash and is reachable from your Bifrost server.

**Discover endpoints or Discover Claims fails with "access to IP ... is not allowed" or "resolves to a disallowed address"** - your IdP is on a private network. Add its IP or CIDR range under **Trusted Networks** on the Provider Configuration screen (see Step 5), then retry. If the error names `localhost` or `metadata.google.internal`, those hosts can never be trusted - use the IdP's real private address or internal DNS name.

**Discover endpoints fails with "URL scheme must be https"** - the guard on discovery requires TLS even for internal issuers. Terminate HTTPS in front of your IdP with a certificate your Bifrost host trusts.

**JWKS validation fails** - Bifrost fetches `<issuer>/.well-known/openid-configuration` to discover the JWKS endpoint. Ensure this URL is reachable from your Bifrost host.

**Audience mismatch** - set the **Audience** field in Bifrost to match the `aud` claim in the JWT. Leave blank to default to the Client ID.

**Claims are present in Discover Claims but role mapping is not working** - confirm the claim name matches exactly what the IdP sends (case-sensitive, including namespacing). Dotted paths (e.g. `realm_access.roles`) are supported.

**Login fails after successful IdP authentication** - check that the redirect URI in your IdP exactly matches `https://<your-bifrost-domain>/login`. Trailing slashes and path differences are not allowed.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
