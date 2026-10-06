---
title: "How Identity Sync Works: The sync engine, step by step (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use How Identity Sync Works: The sync engine, step by step (cont. 1)."
relates_to: ["bifrost-enterprise-how-identity-sync-works", "bifrost-enterprise-how-identity-sync-works-2", "bifrost-enterprise-how-identity-sync-works-4"]
---

# How Identity Sync Works

> Source: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use How Identity Sync Works: The sync engine, step by step (cont. 1).

## The sync engine, step by step (cont. 1)

* **A login that resolves to no role is rejected.** If the sign-in token carries no mapping to any Bifrost role, sign-in is denied (HTTP 403) and no session is created - there is no implicit fallback role. This applies to *every* user, including the very first one: Admin must be established deliberately (via a claim→role mapping or by seeding the first admin through provisioning), never implicitly by who signs in first.
* **A returning user whose login token omits the role attribute entirely still logs in - and keeps their existing role.** An *absent* attribute is treated as "the IdP said nothing," not as a removal, so Bifrost preserves the role it already trusts. This is deliberately different from an attribute that is *present but matches no mapping* - that's an authoritative "this user has no role," which clears the role and rejects the login. In short: **omitted → keep the current role and sign in; present-but-unmatched → denied.** (This preservation applies to returning users only; a brand-new user with no role attribute has nothing to preserve and is rejected.)
* **The order (teams → business units → role) is identical on the SCIM push path**, so both channels produce the same end state.
* **Removal requires an authoritative signal.** A membership is only removed when the token actually carried the relevant attribute and it no longer matches - never because a claim happened to be missing.

***

## Claims across the user lifecycle

The same engine behaves slightly differently depending on *when* it runs. Here's how claims come into play at each stage.

## At login

The user completes SSO, Bifrost exchanges the authorization code for tokens, validates the token signature against your IdP's published keys (JWKS), and creates or updates the user. Then the full engine runs on the sign-in token's claims. This is the most complete picture Bifrost will have of the user, because the sign-in token typically carries the richest set of claims.

## At token refresh

Dashboard sessions don't force a re-login every time a token expires. Instead, Bifrost uses a stored refresh token to silently obtain a fresh token in the background, then re-runs the engine on the **fresh** claims. The effect: **a change you make in the IdP (a new group, a role change) lands on the next refresh - you don't have to wait for the user to sign out and back in.**

## At in-request session refresh

For live API/dashboard requests, Bifrost keeps a session record with its own lifetime. **While that session is valid, Bifrost trusts it and makes no call to your IdP** - this keeps the request path fast. Only once the session lifetime has elapsed does an incoming request trigger a refresh-and-resync inline, using the same mechanism as above.

To avoid hammering your IdP, the session lifetime has a **30-minute floor**. Some providers (Keycloak, for example) issue very short-lived tokens; without the floor, nearly every request would trigger a refresh. Sessions are also hard-capped at **30 days**, after which a full re-login is required.

<Note>
  **Why partial tokens don't break things:** refresh and session-refresh tokens sometimes carry fewer claims than the original sign-in token. The claim-memory step (step 4 above) is what lets Bifrost tell the difference between "the IdP removed this" and "this token just didn't include it" - so a slim refresh token never accidentally strips a user's access.
</Note>
