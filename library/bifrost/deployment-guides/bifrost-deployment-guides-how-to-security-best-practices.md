---
title: "Security best practices"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Security best practices."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices-2.md
---

# Security best practices

> Source: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security best practices.

> Best practices for hosting Bifrost on the public internet: strong dashboard credentials, enforced inference auth, locked-down CORS, and reverse-proxy security headers.

> [!WARNING]
>
> Read this before you expose Bifrost to the internet. Bifrost includes secure defaults, but a public deployment is only as safe as the controls you actually turn on. By default the dashboard and inference endpoints are reachable by anyone who can route to the host. The items below are the minimum hardening for any gateway that is reachable from outside your private network.

Most of these controls live on the Security Settings page in the dashboard at /workspace/config/security, or in your config.json (inference and CORS controls under the client block; dashboard credentials under governance.auth_config). The rest live in the reverse proxy in front of Bifrost.

## 1. Use a strong dashboard password

The dashboard can be protected with Password protect the dashboard on the Security Settings page (an admin username + password). Anyone who reaches the dashboard URL without credentials can read configuration, virtual keys, and logs, so this is the first thing to turn on for a public host.

> [!WARNING]
>
> Set the admin password before exposing the port, not after. Until an admin account exists, PUT /api/config is itself reachable without credentials - this is intentional, zero-config UX for a fresh local instance, but it means anyone who reaches an exposed, not-yet-configured instance first can create the admin account before you do. Starting in Bifrost 2.0.0-prerelease3, creating the *first* admin account additionally requires a setup token that you configure ahead of time via setup_token in config.json (or the BIFROST_SETUP_TOKEN environment variable) - paste that same value into the Setup token field shown alongside the username/password fields the first time you enable auth. If you haven't configured one, first-admin creation is rejected until you do. See [Setting up auth](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth.md) for the full flow. The token is required for first-admin creation; afterwards it doubles, together with the stored admin password, as the proof needed to re-enable authentication or change the admin credentials via PUT /api/config while authentication is disabled (auth_config.current_password or auth_config.setup_token), so an open instance cannot have its admin account replaced by whoever reaches it first.

> [!NOTE]
>
> Password policy is enforced starting OSS v1.6.0 and Enterprise v1.5.0. On these versions Bifrost validates the password both in the UI and on the server before saving, and rejects weak values with HTTP 400. On earlier versions there was no strength check at all. If you are running an older build, choose a strong password manually (and upgrade as soon as you can).

## 1. Use a strong dashboard password (cont. 1)

The enforced policy requires every dashboard password to have:

* At least 12 characters
* At least one uppercase letter
* At least one lowercase letter
* At least one number
* At least one special character

```json theme={null}
{
    "auth_config": {
      "is_enabled": true,
      "admin_username": "admin",
      "admin_password": "env.BIFROST_ADMIN_PASSWORD"
    }
}
```

> [!TIP]
>
> Reference the password from an environment variable or secret (env.VAR_NAME) instead of hardcoding a literal value in config.json. Env/secret references are stored as-is; literal passwords are hashed before storage.

For Enterprise deployments, prefer SSO / OIDC over a shared dashboard password so every operator who can change configuration is a known, traceable identity. See the [security hardening guide](by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-security-hardening.md) and the SSO setup guides ([Okta](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta.md), [Entra](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra.md), [Keycloak](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-keycloak.md), [Zitadel](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-zitadel.md), [Google Workspace](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace.md)).
