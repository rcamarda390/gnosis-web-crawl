---
title: "Gateway Authentication: How the OAuth Connect Flow Works"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway Authentication: How the OAuth Connect Flow Works."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-3.md
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway Authentication: How the OAuth Connect Flow Works.

## How the OAuth Connect Flow Works

When mcp_server_auth_mode is both or oauth, Bifrost is a full OAuth 2.1 authorization server for the /mcp resource. A client that doesn't yet have a token discovers the server, identifies itself with a client metadata document or by registering, and walks the user through a browser consent step.

```mermaid theme={null}
sequenceDiagram
    participant C as MCP Client
    participant U as User (Browser)
    participant B as Bifrost
    participant D as Document host

    C->>B: GET /mcp (no token)
    B-->>C: 401 + WWW-Authenticate (resource metadata URL)
    C->>B: GET /.well-known/oauth-protected-resource + authorization-server
    opt Client has no metadata document
        C->>B: POST /oauth2/register (Dynamic Client Registration)
    end
    C->>U: Open /oauth2/authorize (PKCE) in browser
    U->>B: Authorization request
    opt Client has a metadata document
        B->>D: Fetch the document (cached afterwards)
        D-->>B: Client name and redirect URIs
    end
    U->>B: Consent page — choose identity
    B-->>U: Redirect with authorization code
    U-->>C: Code delivered to client redirect URI
    C->>B: POST /oauth2/token (code + PKCE verifier)
    B-->>C: access_token (JWT) + refresh_token
    C->>B: GET/POST /mcp (Authorization: Bearer <JWT>)
    B-->>C: Tools available
```

The flow follows current OAuth standards so off-the-shelf MCP clients work without custom code:

* Protected resource metadata (RFC 9728) — the 401 response points clients at the discovery documents.
* Client ID Metadata Documents — a client identifies itself with the address of a document it publishes; nothing is registered with Bifrost.
* Dynamic Client Registration (RFC 7591) — clients self-register; no manual client setup.
* PKCE (S256) — public clients authenticate without a shared secret.
* Resource indicators (RFC 8707) — tokens are bound to the /mcp resource via the aud claim.

## Client ID Metadata Documents

An MCP client can use the HTTPS address of a metadata document it publishes as its client ID, instead of registering with Bifrost. Bifrost reads the document during sign-in and advertises support in its discovery metadata, so clients that support documents use them automatically. There is nothing to configure.

Bifrost accepts a document when:

* its address uses HTTPS, has a path, and resolves to a public address. Private and loopback addresses are refused;
* it is served directly from that address, without a redirect, and is no larger than 64 KB;
* its client_id is exactly that address, and it lists a client name and at least one redirect URI;
* the client is public, with no client secret;
* its redirect URIs pass the same checks as a registered client's. Remote callbacks must be listed in allowed_redirect_uris.

Bifrost caches a document for as long as its HTTP cache headers allow, between 1 minute and 24 hours, and for 1 hour when they say nothing. A document that could not be used is retried after 1 minute.

Clients that registered before this support keep their registration and existing grants.
