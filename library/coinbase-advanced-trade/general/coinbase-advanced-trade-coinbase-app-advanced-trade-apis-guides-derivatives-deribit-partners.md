---
title: "Deribit Registered Partners — Migration Guide"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/deribit-partners
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Deribit Registered Partners — Migration Guide."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-deribit-partners-2.md
---

# Deribit Registered Partners — Migration Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/deribit-partners · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deribit Registered Partners — Migration Guide.

> This is the migration guide for existing registered Deribit partners.

## Summary

Coinbase integrated Deribit on October 1, 2026. Your existing Deribit users are unaffected. They keep their Deribit accounts and credentials, and you keep receiving rebates from them.
What changed is your new users: they now arrive with Coinbase credentials.
Your integration therefore serves a mix of existing users on Deribit credentials and new users on Coinbase credentials. That takes some integration work: route each user to the correct endpoint, and add the auth path for new (Coinbase) users.

## What changes — and what doesn't

| Cohort | What changed |
| :- | :- |
| \*\*Your existing Deribit users\*\* | Unaffected. They keep their Deribit accounts, credentials, and UX. No migration. You keep receiving rebates from them. |
| \*\*Your new users\*\* | Can no longer self-serve at deribit.com. They onboard through Coinbase and arrive with Coinbase credentials. |

## Route per user

Existing and new users hold different credentials, so your integration selects the base URL and auth model per user, based on how they onboarded.
| End-user cohort | Account type | Base URL (REST / WebSocket) | Auth model |
| :- | :- | :- | :- |
| \*\*Existing users\*\* | Deribit-native | https://www.deribit.com/api/v2 · wss://www.deribit.com/ws/api/v2 | Deribit OAuth / Deribit API key |
| \*\*New users\*\* | Coinbase | https://drb.coinbase.com/api/v2 · wss://drb.coinbase.com/ws/api/v2 | Coinbase CDP key or OAuth2 via token exchange |

## Authentication

\* \*\*Existing users\*\* keep their native Deribit authentication (Deribit OAuth or Deribit API key) — unchanged from today.
\* \*\*New users\*\* authenticate with Coinbase credentials — either a CDP API key or OAuth2 — by calling public/auth to obtain a Deribit access token (HTTP) or an authenticated session (WebSocket).
\*\*Tokens\*\* — the following tokens are used in the authentication flows:
| Token | What it is | Issued by | Lifetime | Reference |
| :- | :- | :- | :- | :- |
| cdp jwt | short-lived JWT signed with the user's CDP API key | you, signed locally | \~120s | [API key auth](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md) |
| oauth2 access token | the user's Coinbase OAuth2 access token | POST login.coinbase.com/oauth2/token | 1 hour | [Access & refresh tokens](https://docs.cdp.coinbase.com/coinbase-app/oauth2-integration/access-and-refresh-tokens.md) |
| deribit access token | Deribit bearer token from public/auth, HTTP only; on WebSocket the socket itself is authenticated (no token) | Deribit public/auth | \~15m (HTTP) · \~50m session (WS) | [Deribit API docs](https://docs.deribit.com) |
> [!NOTE]
>
> \*\*Authenticate over the transport you will use:\*\* an HTTP token cannot authenticate a WebSocket, and vice versa.

## API Keys - Private Access Sequence

> [tab] HTTP
>
> CDP API key HTTP authentication flow
>
> \* You create a JWT, no round-trip to Coinbase. See [creating a JWT](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md#generating-a-jwt).
> \* It lasts only \~120s, use a fresh JWT for every public/auth call.
> \* You need to provide the Deribit access token on each private method call.
> \* Refresh the Deribit access token every 15 minutes.
> [tab] WebSocket
>
> CDP API key WebSocket authentication flow
>
> \* You create a JWT, no round-trip to Coinbase. See [creating a JWT](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md#generating-a-jwt).
> \* It lasts only \~120s, use a fresh JWT for every public/auth call.
> \* When you call public/auth that authorizes the websocket session, no return token is needed to access private methods.
> \* Refresh the websockets authentication before it expires (\~50 minutes).
