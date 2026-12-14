---
title: "OAuth 2.0 Authentication: Client ID Metadata Documents (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth 2.0 Authentication: Client ID Metadata Documents (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-5.md
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth 2.0 Authentication: Client ID Metadata Documents (cont. 1).

## Client ID Metadata Documents (cont. 1)

* The authorization server has to fetch the document, so Bifrost must be reachable over public HTTPS, or you host the document yourself. Set mcp_external_client_url if Bifrost sits behind a proxy. When Bifrost is on a local or plain-HTTP address and no hosted copy is set, the setting is refused when you save the client.
* It replaces the client ID and secret, so it cannot be combined with a Client ID.
* The authorization server must actually accept client metadata documents. If it does not, sign-in fails on its page; enter a client ID registered with that authorization server instead. Turning the setting off is not enough when the server advertises support, since Bifrost then still uses the document automatically.

If Bifrost's public address changes later, the client ID moves to the document at the new address on the next sign-in, and existing sessions have to sign in again. If you host the document yourself, the client ID stays the same, but you have to publish the document again with the new callback.

## Hosting the document yourself

The authorization server fetches Bifrost's document during sign-in. If Bifrost runs on a private network that the authorization server cannot reach, publish a copy of the document on a public host and tell Bifrost where it is. Only the document has to be public: after sign-in, the authorization server sends the user's browser back to Bifrost's callback, so Bifrost itself can stay private.

1. Set mcp_external_client_url to the address your users' browsers reach Bifrost on, including the server.base_path prefix if Bifrost is served under one (for example https://bifrost.example.com/bifrost). Bifrost does not add the prefix itself.
2. Set the URL the copy will be published at, under MCP Settings > Advanced Settings > Client Metadata Document URL, or mcp_client_metadata_url in config.json:

   ```json theme={null}
   {
     "client": {
       "mcp_external_client_url": "https://bifrost.internal.example.com",
       "mcp_client_metadata_url": "https://public.example.com/bifrost/client.json"
     }
   }
   ```

   It must be an HTTPS URL with a path and no query or fragment, and supports env var syntax ("env.MY_VAR").
3. Save, then open Bifrost's document from the link under the setting. It now names your URL as its client_id.
4. Publish that document unchanged at your URL. The host must answer with the document directly, without redirects, and resolve to a public address.

Bifrost then signs in with your URL as its client ID, and moves existing servers that use its document to the new URL on their next sign-in. Their sessions have to sign in again.

Keep the published copy in step with Bifrost:

## Hosting the document yourself (cont. 1)

* Its client_id must match the URL Bifrost presents: the one you set, with the scheme and host in lowercase and no :443 port. Publishing the document unchanged gets this right.
* Its redirect_uris lists Bifrost's callback under mcp_external_client_url. If you change that URL, publish the document again, or sign-in fails with a redirect URI mismatch.
* Authorization servers may cache the document, so a republished copy can take a while to be picked up.
* Some authorization servers require the callback to be on the same host as the document. Such a server refuses the copy; enter a client ID registered with it instead.

Leave the setting empty to have Bifrost serve the document itself again.
