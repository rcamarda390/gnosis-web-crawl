---
title: "User Provisioning (OIDC + SCIM): Supported Identity Providers"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/user-provisioning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use User Provisioning (OIDC + SCIM): Supported Identity Providers."
relates_to: ["bifrost-enterprise-user-provisioning", "bifrost-enterprise-user-provisioning-3"]
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/user-provisioning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use User Provisioning (OIDC + SCIM): Supported Identity Providers.

## Supported Identity Providers

Pick your IdP to follow a step-by-step setup guide. All providers share the same Bifrost configuration surface — the only difference is how the OAuth client and role/group claims are created on the provider side.

<CardGroup cols={3}>
  <Card title="Okta" icon="https://mintcdn.com/bifrost/NiXdMFzR556OtAKA/media/okta-card.svg?fit=max&auto=format&n=NiXdMFzR556OtAKA&q=85&s=dad49ea359a92b032d3cf12cfb877010" href="/enterprise/setting-up-okta/oidc" width="63" height="63" data-path="media/okta-card.svg">
    OIDC with Org or Custom Authorization Servers, plus group-to-role mapping and API tokens for bulk user sync and 24-hour background reconciliation.
  </Card>

  <Card title="Microsoft Entra" icon="microsoft" href="/enterprise/setting-up-entra/oidc">
    Entra ID (Azure AD) with app roles, group claims, and v1.0 / v2.0 token support.
  </Card>

  <Card title="Keycloak" icon="https://mintcdn.com/bifrost/NiXdMFzR556OtAKA/media/keycloak-card.svg?fit=max&auto=format&n=NiXdMFzR556OtAKA&q=85&s=f9754101fecefd9c17cd89fca905b8f4" href="/enterprise/setting-up-keycloak/oidc" width="24" height="24" data-path="media/keycloak-card.svg">
    Self-hosted or managed Keycloak with OIDC login and Admin REST API based user provisioning.
  </Card>

  <Card title="Zitadel" icon="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/zitadel-card.svg?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=91d42895b751d06318286bc57b75092e" href="/enterprise/setting-up-zitadel/oidc" width="512" height="512" data-path="media/zitadel-card.svg">
    Cloud or self-hosted Zitadel with project-scoped role claims and service-account-based provisioning.
  </Card>

  <Card title="Google Workspace" icon="google" href="/enterprise/setting-up-google-workspace">
    Google Workspace domains with OAuth login plus optional Directory API sync via a service account.
  </Card>

## Supported Identity Providers (cont. 1)

  <Card title="Auth0" icon="https://mintcdn.com/bifrost/VbTAwWz3ZgtDaO_P/media/auth0-card.svg?fit=max&auto=format&n=VbTAwWz3ZgtDaO_P&q=85&s=c71c48214ea850899aaa6ac5bcb7a85f" href="/enterprise/setting-up-auth0/oidc" width="800" height="800" data-path="media/auth0-card.svg">
    Auth0 with Post Login Actions for custom claims, role-to-role mapping, and optional M2M app for bulk user sync.
  </Card>

  <Card title="Generic OIDC" icon="fingerprint" href="/enterprise/setting-up-generic-oidc/oidc">
    Any standards-compliant OIDC provider — PingIdentity, ForgeRock, OneLogin, JumpCloud, and others not covered by a dedicated guide.
  </Card>
</CardGroup>

***

## How it works

<Frame>
  <img src="https://mintcdn.com/bifrost/DI7XIVV33XNLaXJJ/media/user-provisioning/scim-flow.png?fit=max&auto=format&n=DI7XIVV33XNLaXJJ&q=85&s=58127e875614995b10cb57297ece2ef9" alt="OIDC authentication and provisioning flow" width="1986" height="1782" data-path="media/user-provisioning/scim-flow.png" />
</Frame>
