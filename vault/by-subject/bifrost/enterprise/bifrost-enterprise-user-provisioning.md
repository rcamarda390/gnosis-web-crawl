---
title: "User Provisioning (OIDC + SCIM)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/user-provisioning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use User Provisioning (OIDC + SCIM)."
relates_to: ["bifrost-enterprise-user-provisioning-2"]
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/user-provisioning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use User Provisioning (OIDC + SCIM).

> Authenticate users, sync teams, and provision roles, business units, and access profiles from your identity provider using OAuth 2.0 / OIDC, background directory sync, and inbound SCIM 2.0.

## Overview

Bifrost Enterprise connects your organization's identity provider to Bifrost through OAuth 2.0 / OIDC login, provider-backed directory sync, and inbound SCIM 2.0 provisioning. A single configuration gives you:

* **Single sign-on (SSO)** via OAuth 2.0 / OIDC with JWKS-based JWT validation
* **Automatic role assignment** using custom claims, app roles, or group-to-role mappings
* **Team synchronization** from IdP groups into Bifrost teams
* **Business unit mapping** from IdP attributes to Bifrost business units
* **Access profile mapping** from IdP attributes to Bifrost access profiles
* **Bulk user provisioning** with filter-preview before import
* **Background lifecycle reconciliation** every **24 hours** for imported users
* **OIDC session refresh checks** every **15 minutes** to confirm users are still active with the IdP
* **Silent token refresh** using server-stored refresh tokens when the user remains active
* **Inbound SCIM 2.0** — IdPs can push user and group changes to Bifrost in real time via the `/scim/v2` API

Once configured, users sign in to Bifrost with their corporate credentials and inherit the right [role and permissions](./rbac) immediately — no manual account creation.

<Tip>
  **New to how this works?** Read [How identity sync works](./how-identity-sync-works) first - it explains how Bifrost turns IdP claims into roles, teams, business units, and access profiles, how login / refresh / SCIM paths differ, and how partial tokens are handled.
</Tip>

## Overview (cont. 1)

<Note>
  **OIDC or SCIM satisfies dashboard authentication.** Bifrost Enterprise treats the dashboard and admin API as
  authenticated when OAuth 2.0 / OIDC login or inbound SCIM 2.0 provisioning is configured. You do not need to
  additionally enable [basic dashboard authentication](/quickstart/gateway/setting-up-auth) with an admin username
  and password. Anywhere the docs require "dashboard auth to be configured", such as creating a custom-path plugin
  in [v2.0.0](/enterprise/migration-guides/v2.0.0), an OIDC or SCIM deployment already meets that requirement.
</Note>

<Frame>
  <img src="https://mintcdn.com/bifrost/DI7XIVV33XNLaXJJ/media/user-provisioning/scim-overview.png?fit=max&auto=format&n=DI7XIVV33XNLaXJJ&q=85&s=6a963832fd90a5c7c860f26beee95b46" alt="User Provisioning overview in Bifrost dashboard" width="3476" height="2270" data-path="media/user-provisioning/scim-overview.png" />
</Frame>

***
