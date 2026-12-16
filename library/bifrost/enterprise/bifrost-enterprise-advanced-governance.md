---
title: "User Provisioning (OIDC + SCIM)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/advanced-governance.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use User Provisioning (OIDC + SCIM)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-2.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/advanced-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use User Provisioning (OIDC + SCIM).

> Authenticate users, sync teams, and provision roles, business units, and access profiles from your identity provider using OAuth 2.0 / OIDC, background directory sync, and inbound SCIM 2.0.

## Overview

Bifrost Enterprise connects your organization's identity provider to Bifrost through OAuth 2.0 / OIDC login, provider-backed directory sync, and inbound SCIM 2.0 provisioning. A single configuration gives you:

* Single sign-on (SSO) via OAuth 2.0 / OIDC with JWKS-based JWT validation
* Automatic role assignment using custom claims, app roles, or group-to-role mappings
* Team synchronization from IdP groups into Bifrost teams
* Business unit mapping from IdP attributes to Bifrost business units
* Access profile mapping from IdP attributes to Bifrost access profiles
* Project mapping from IdP attributes to Bifrost projects
* Bulk user provisioning with filter-preview before import
* Background directory sync on a schedule you choose (default every 24 hours) when SCIM Provisioning is off
* Silent session refresh using server-stored refresh tokens, so IdP changes land without a new sign-in
* Inbound SCIM 2.0 — IdPs can push user and group changes to Bifrost in real time via the /scim/v2 API

Once configured, users sign in to Bifrost with their corporate credentials and inherit the right [role and permissions](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) immediately — no manual account creation.

> [!TIP]
>
> New to how this works? Read [How identity sync works](by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md) first - it explains how Bifrost turns IdP claims into roles, teams, business units, and access profiles, how login / refresh / SCIM paths differ, and how partial tokens are handled.

## Overview (cont. 1)

> [!NOTE]
>
> OIDC or SCIM satisfies dashboard authentication. Bifrost Enterprise treats the dashboard and admin API as
> authenticated when OAuth 2.0 / OIDC login or inbound SCIM 2.0 provisioning is configured. You do not need to
> additionally enable [basic dashboard authentication](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth.md) with an admin username
> and password. Anywhere the docs require "dashboard auth to be configured", such as creating a custom-path plugin
> in [v2.0.0](by-subject/bifrost/enterprise/bifrost-enterprise-migration-guides-v2-0-0.md), an OIDC or SCIM deployment already meets that requirement.

User Provisioning overview in Bifrost dashboard

## Supported Identity Providers

Pick your IdP to follow a step-by-step setup guide. All providers share the same Bifrost configuration surface — the only difference is how the OAuth client and role/group claims are created on the provider side.

> [card] [Okta](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc.md)
>
> OIDC with Org or Custom Authorization Servers, plus group-to-role mapping and API tokens for bulk user sync and 24-hour background reconciliation.

> [card] [Microsoft Entra](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc.md)
>
> Entra ID (Azure AD) with app roles, group claims, and v1.0 / v2.0 token support.

> [card] [Keycloak](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-keycloak-oidc.md)
>
> Self-hosted or managed Keycloak with OIDC login and Admin REST API based user provisioning.

> [card] [Zitadel](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-zitadel-oidc.md)
>
> Cloud or self-hosted Zitadel with project-scoped role claims and service-account-based provisioning.

> [card] [Google Workspace](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace.md)
>
> Google Workspace domains with OAuth login plus optional Directory API sync via a service account.

> [card] [Auth0](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-auth0-oidc.md)
>
> Auth0 with Post Login Actions for custom claims, role-to-role mapping, and optional M2M app for bulk user sync.

> [card] [Generic OIDC](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-oidc.md)
>
> Any standards-compliant OIDC provider — PingIdentity, ForgeRock, OneLogin, JumpCloud, and others not covered by a dedicated guide.
