---
title: "How Identity Sync Works: ID token vs. access token"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use How Identity Sync Works: ID token vs. access token."
relates_to: ["bifrost-enterprise-how-identity-sync-works", "bifrost-enterprise-how-identity-sync-works-3", "bifrost-enterprise-how-identity-sync-works-5"]
---

# How Identity Sync Works

> Source: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use How Identity Sync Works: ID token vs. access token.

## ID token vs. access token

Bifrost reads claims from whichever token actually carries the authoritative identity information for your provider:

* **For most providers** (Google, Okta, Entra, Auth0, generic OIDC) Bifrost reads the **ID token**. Its issuer is guaranteed to match the OIDC discovery document, which some access tokens don't.
* **For Keycloak** (and any unrecognized provider) Bifrost reads the **access token**, because Keycloak places its role claims (`realm_access` / `resource_access`) there - reading the ID token would lose them.

If a refresh returns no usable token for a provider that needs the ID token, Bifrost keeps the session valid but **skips** claim reconciliation for that cycle rather than sync off the wrong token and drop the user's access.

***

## How often each thing happens

| Mechanism | Cadence | Notes |
| - | - | - |
| **Login sync** | Once per sign-in | Full engine run. |
| **Token / session refresh** | On demand, session-lifetime driven | Not a timer. Session lifetime floored at 30 min, capped at 30 days. |
| **Background reconciliation** (role/team/BU + deprovisioning) | Every **24 hours** | Plus once at startup. **Skipped when SCIM is configured.** |
| **Permission cache refresh** | Every **5 minutes** | A safety net that propagates role/permission changes across cluster nodes. This is *not* an identity sync - it doesn't call your IdP. |
| **Bulk directory import** | On demand | Admin-triggered from the dashboard. |
| **SCIM push** | Real time | Whenever your IdP sends an operation. |

<Warning>
  The 24-hour background reconciliation only runs when **no** SCIM provider is configured. If you rely on SCIM for provisioning, deprovisioning happens over the SCIM channel instead - see below.
</Warning>

***

## When SCIM is enabled

Turning on inbound SCIM gives your IdP a real-time push channel. How it interacts with claim-based sync depends on the mode you choose:

| Mode | Who is authoritative | Behavior |
| - | - | - |
| **SCIM off** | OIDC claims | Claims always drive sync. Background reconciliation and OIDC-based deprovisioning are active. |
| **SCIM on - Both** (default) | OIDC **and** SCIM | Both channels sync. A team assigned by SCIM can still be reclaimed by OIDC if an authoritative claim no longer matches it. |
| **SCIM on - SCIM only** | SCIM | The freeze: claim-driven paths apply **no** role/team/BU changes. SCIM is the single source of truth. |

In **SCIM-only** mode specifically:

* **Login and refresh make no role/team/BU changes** - they stop at the engine's freeze gate. The background sweep remains disabled while SCIM is configured.
* **User profiles are frozen** - an OIDC login won't overwrite the identity attributes SCIM provisioned.
* **New users must be pushed via SCIM.** An OIDC login for an unknown user is rejected with a "provision via SCIM" error rather than creating the account just-in-time.
* **Only SCIM deprovisions.** A failed token refresh will **never** delete a user; only a SCIM deactivation (`active: false`) or DELETE removes them. This is what we mean by *SCIM owns deprovisioning*.

## The SCIM push path

SCIM writes don't go through the claim engine - they're the SCIM-native equivalent:

1. Your IdP sends a user create/update or a group membership change.
2. Bifrost applies the attributes or memberships from the SCIM payload.
3. Bifrost **recomputes the user's role from the union of everything SCIM currently knows** - all group memberships plus all stored user attributes. Because it reconsiders the complete picture rather than just the incoming delta, the result is the same regardless of the order operations arrive in.
4. Group changes are also mirrored into the user's claim memory, so if a later (degraded) OIDC token ever does flow through, it reconciles against SCIM's current view rather than an outdated one.

Every SCIM write commits to the database and broadcasts to all cluster nodes before the response is returned, and only SCIM-managed memberships are touched - manually assigned roles and teams are preserved. See [Inbound SCIM 2.0 provisioning](./user-provisioning#inbound-scim-20-provisioning).

***
