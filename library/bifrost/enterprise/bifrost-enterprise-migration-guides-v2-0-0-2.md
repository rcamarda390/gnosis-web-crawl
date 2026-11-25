---
title: "Migrating to Enterprise v2.0.0: Note for SCIM Deployments"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/migration-guides/v2.0.0.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Migrating to Enterprise v2.0.0: Note for SCIM Deployments."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-migration-guides-v2-0-0.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-migration-guides-v2-0-0-3.md
---

# Migrating to Enterprise v2.0.0

> Source: https://docs.getbifrost.ai/enterprise/migration-guides/v2.0.0.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrating to Enterprise v2.0.0: Note for SCIM Deployments.

## Note for SCIM Deployments

This is not an additional breaking change: no action is required, and nothing behaves differently for existing SCIM deployments after upgrading. It's a transparency note about how inherited Breaking Change 2 (above) interacts with SCIM.

How SCIM authentication relates to /api/plugins: SCIM's own inbound provisioning requests (the identity provider calling /scim/v2/* to create/update/deprovision users) authenticate via a separate per-provider bearer "provisioning token," validated by authorizeSCIMProvisioning(). Those routes are registered with no middleware chain at all: they never touch /api/plugins, and the provisioning token cannot be used to call it.

What does change under the hood: when SCIM is enabled, the OSS AuthMiddleware (the component that sets the flag inherited Breaking Change 2 checks for) is never initialized. It's replaced in the admin-route middleware chain (the same chain that guards /api/plugins) by SCIMController.Middleware(). Because that flag is only ever set by the OSS AuthMiddleware, the createPlugin/updatePlugin auth check from Breaking Change 2 never fires under SCIM: it becomes inert.

> [!NOTE]
>
> This is not currently exploitable. SCIMController.Middleware() is fail-closed on every admin route it guards, including /api/plugins: a missing or invalid session returns 401, and a misconfigured SCIM provider returns 500. There is no "auth disabled" fallback path the way OSS AuthMiddleware has one. An unauthenticated caller cannot reach /api/plugins under SCIM regardless of whether the plugin-specific check fires.

## Note for SCIM Deployments (cont. 1)

The practical implication: under SCIM, protection for the custom-plugin-path endpoint rests entirely on SCIMController.Middleware()'s own fail-closed behavior, rather than on the layered, defense-in-depth check that non-SCIM deployments get in addition to their own auth middleware. If you rely on SCIM for dashboard authentication, treat SCIMController.Middleware()'s correctness as the sole safeguard for this endpoint rather than assuming the OSS-documented check is also active.

## Plugin Transport Hooks: New Pre-Auth Phase

OSS v2.0.0 adds HTTPTransportPreAuthHook, which runs before the transport authenticates a request, and moves HTTPTransportPreHook to run after authentication (see [Breaking Change 4](https://docs.getbifrost.ai/migration-guides/v2.0.0.md#breaking-change-4-httptransportprehook-now-runs-after-authentication)). On Enterprise the ordering half of that change is not new — HTTPTransportPreHook has run after the SCIM and API-key middlewares since the release that introduced the desktop agent. What is new is a phase that runs *before* them.

Who is affected: any custom plugin that supplies a credential — deriving a virtual key from an upstream identity header, rewriting an Authorization header — from HTTPTransportPreHook.

On Enterprise this has been silently ineffective for SCIM deployments, and the symptom depends on whether an identity provider is configured:

| Deployment | Credential injected from HTTPTransportPreHook |
| - | - |
| Identity provider configured, enforce_auth_on_inference on | Never seen. Inference auth rejects the request with 401 before the plugin runs |
| No identity provider | Still works. The injected key is not seen by the auth middlewares, but it does reach governance downstream, which validates it |

The second row is why this often looks like an SSO-specific bug: the same plugin binary works on a deployment without an IdP and fails on one with it.

How to fix it: rename the function to HTTPTransportPreAuthHook. It receives the same *HTTPRequest — headers, query, path params and body — and applies the same mutations, so the hook body does not change. After the rename the plugin behaves identically with or without an identity provider.

> [!NOTE]
>
> Ordering with large payloads. The request-body snapshot now happens in the pre-auth phase, so the large-payload threshold middleware moved ahead of it. A body above large_payload.request_threshold_bytes is still skipped rather than copied, exactly as before. No configuration change is required.
