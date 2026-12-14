---
title: "OAuth 2.0 Authentication: Dynamic Client Registration (RFC 7591)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/oauth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OAuth 2.0 Authentication: Dynamic Client Registration (RFC 7591)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-4.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-oauth-6.md
---

# OAuth 2.0 Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/oauth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OAuth 2.0 Authentication: Dynamic Client Registration (RFC 7591).

## Dynamic Client Registration (RFC 7591)

If your OAuth provider supports DCR, omit client_id and client_secret and provide a registration_url (or just a server_url for discovery):

```json theme={null}
{
  "oauth_config": {
    "registration_url": "https://auth.example.com/oauth/register",
    "server_url":       "https://api.example.com",
    "resource":         "https://api.example.com",
    "scopes": ["mcp:read", "mcp:write"]
  }
}
```

Bifrost will:

1. Discover OAuth endpoints from server_url (if needed)
2. Send the OAuth resource indicator during authorization and token exchange only when resource is provided.
3. Register a new client via registration_url
4. Continue with the standard authorize / token exchange flow

> [!WARNING]
>
> The redirect_uri Bifrost registers with the upstream provider is locked to Bifrost's current public URL (mcp_external_client_url, or the request Host header if unset). If you change Bifrost's public URL later, the upstream provider will reject the next authorize call with "Invalid redirect URI". Plain reauthorization reuses the registered client, so it cannot fix the mismatch on its own: use Reauthorize with a new client so Bifrost re-runs DCR against the new URL. (For manually registered credentials, add the new redirect URI in the provider's dashboard instead, then reauthorize.)

## Client name, website and logo

When a user signs in to an upstream MCP server through Bifrost, that server's consent screen names the application asking for access. By default it shows Bifrost MCP Gateway. You can replace it with your own name, and add your website and logo, so users see a name they recognize.

| Setting | What users see | When left empty |
| - | - | - |
| Client name | The application name on the consent screen | Bifrost MCP Gateway |
| Client website URL | A link to the application's website | Bifrost's own public URL in the client metadata document; nothing is sent with Dynamic Client Registration |
| Logo URL | The logo next to the name | No logo |

The same values are used for every upstream MCP server, both in Bifrost's client metadata document and when it registers through Dynamic Client Registration. Whether a server shows the website and logo is up to that server.

> [tab] Web UI
>
> Open MCP Settings > Advanced Settings, fill in the fields under Client identity, then save.

> [tab] API
>
> PUT /api/config takes the whole client_config, so read the current one, set the fields, and send it back. Both calls need the admin credentials:
>
> ```bash theme={null}
> curl -s -u "$BIFROST_ADMIN_USER:$BIFROST_ADMIN_PASSWORD" http://localhost:8080/api/config \
>   | jq '{client_config: (.client_config + {
>       mcp_oauth_client_name: "Acme AI Gateway",
>       mcp_oauth_client_uri: "https://acme.example.com",
>       mcp_oauth_logo_uri: "https://acme.example.com/logo.png"
>     })}' \
>   | curl -X PUT -u "$BIFROST_ADMIN_USER:$BIFROST_ADMIN_PASSWORD" http://localhost:8080/api/config \
>       -H "Content-Type: application/json" -d @-
> ```
>
> A client_config without one of these fields keeps its current value. Send "" to go back to the default.
