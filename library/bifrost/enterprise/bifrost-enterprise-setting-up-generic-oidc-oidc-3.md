---
title: "SSO using OIDC: Step 5: Configure Bifrost (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use SSO using OIDC: Step 5: Configure Bifrost (cont. 2)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-oidc-2.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use SSO using OIDC: Step 5: Configure Bifrost (cont. 2).

## Step 5: Configure Bifrost (cont. 2)

Map a claim value to a Bifrost role. All matching rules are evaluated. If several rules match, Bifrost picks one using your chosen resolution strategy:

* The role with the most permissions (default)
* The first matching role, by list order (drag rows to set priority)

If no rule matches, login is denied.

Attribute-to-Team Mappings

Map a claim value to a Bifrost team. All matching rules apply.

* Use a specific value (e.g. engineering) to map that exact claim value to a named team
* Use * to sync the claim value directly as the team name
* Use ${*} to extract part of the string - e.g. /${*} matches /Engineering and creates team Engineering

Attribute-to-Business Unit Mappings

Same wildcard support as team mappings. When a rule matches, the resolved business unit is assigned to the user, and all matching rules apply, so a user can belong to several business units at once.

Bifrost Attribute Mapping screen showing role and team mapping rules configured for the generic OIDC provider

Attribute Mapping - configure role, team, and business unit rules based on the claims your IdP sends.

> [!NOTE]
>
> Setting a value to * maps the claim value directly as the entity name. Value comparisons are case-insensitive.

Click Next when done.

6. Review and enable

Review your full configuration - connection details, attribute mappings, and SCIM status - then click Save & Enable.

Bifrost Review and Enable screen showing Generic OIDC Provider connection details and configured attribute mappings

Review & Enable - confirm your connection and mappings before activating the provider.

> [!WARNING]
>
> Restart your Bifrost server after enabling for the changes to take effect.

## How background sync works

Bifrost refreshes each OIDC session when it expires (sessions last at least the configured [minimum session lifetime](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md), 30 minutes by default). If a session cannot be refreshed, Bifrost checks with your IdP whether the user is still active; if the IdP reports the user as inactive, Bifrost decommissions that user locally.

For providers that support it, see [SCIM with Generic OIDC](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-scim.md) to enable real-time user and group provisioning.

## Troubleshooting

User is not redirected to the IdP - verify the provider is enabled in Bifrost and the server was restarted after saving. Confirm the Issuer URL has no trailing slash and is reachable from your Bifrost server.

Discover endpoints or Discover Claims fails with "access to IP ... is not allowed" or "resolves to a disallowed address" - your IdP is on a private network. Add its IP or CIDR range under Trusted Networks on the Provider Configuration screen (see Step 5), then retry. If the error names localhost or metadata.google.internal, those hosts can never be trusted - use the IdP's real private address or internal DNS name.

Discover endpoints fails with "URL scheme must be https" - the guard on discovery requires TLS even for internal issuers. Terminate HTTPS in front of your IdP with a certificate your Bifrost host trusts.

JWKS validation fails - Bifrost fetches <issuer>/.well-known/openid-configuration to discover the JWKS endpoint. Ensure this URL is reachable from your Bifrost host.

Audience mismatch - set the Audience field in Bifrost to match the aud claim in the JWT. Leave blank to default to the Client ID.

Claims are present in Discover Claims but role mapping is not working - confirm the claim name matches exactly what the IdP sends (case-sensitive, including namespacing). Dotted paths (e.g. realm_access.roles) are supported.

Login fails after successful IdP authentication - check that the redirect URI in your IdP exactly matches https://<your-bifrost-domain>/login (or https://<your-bifrost-domain>/<prefix>/login under a server.base_path). Trailing slashes and path differences are not allowed.
