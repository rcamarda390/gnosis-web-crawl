---
title: "Gateway Authentication: MCP clients and browsers on different hostnames"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway Authentication: MCP clients and browsers on different hostnames."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-4.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-6.md
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway Authentication: MCP clients and browsers on different hostnames.

## MCP clients and browsers on different hostnames

Some deployments are reached on two hostnames that can't see each other. A typical case: a hosted MCP client runs in its vendor's cloud and reaches Bifrost through a private tunnel, while your users' browsers, and desktop clients like Claude Code, reach Bifrost on your corporate hostname. The issuer has to be a hostname the MCP client can reach, but the sign-in and approval steps happen in the user's browser, which can't open the tunnel hostname.

Set Browser URL (browser_base_url) to the hostname browsers use, and keep the OAuth Issuer URL on the hostname MCP clients use:

| Uses the Browser URL | Stays on the issuer URL |
| - | - |
| The page the MCP client opens in the browser to start sign-in | The issuer identity and the discovery documents MCP clients read |
| The consent page, and Bifrost's sign-in page when you aren't signed in | Client registration, token requests and refreshes |
| Device sign-in pages for client gateways such as Claude Code | MCP calls, and the issuer in every token |

With the Browser URL unset, everything uses the issuer URL, as on a single-hostname deployment.

> [tab] Web UI
>
> 1. Open Config → Security.
> 2. Set OAuth Issuer URL to the hostname your MCP clients reach Bifrost on.
> 3. Set Browser URL to the hostname your users' browsers reach Bifrost on.
> 4. Click Save Changes. The change applies to new sign-ins straight away.

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "mcp_server_auth_mode": "oauth",
>     "oauth2_server_config": {
>       "issuer_url": "https://bifrost-tunnel.example.com",
>       "browser_base_url": "https://bifrost.corp.example.com",
>       "allowed_redirect_uris": ["https://assistant.example.com/oauth/callback"]
>     }
>   }
> }
> ```

Before users sign in, check that:

## MCP clients and browsers on different hostnames (cont. 1)

* Both hostnames reach the same Bifrost. Your proxy on the browser hostname must serve Bifrost's dashboard pages, not only the MCP endpoint, because sign-in and consent are dashboard pages.
* Your identity provider accepts the browser hostname. If users sign in to Bifrost with single sign-on, the sign-in page on the browser hostname must be a registered redirect URI for Bifrost's application at your identity provider.
* The hosted client's callback is allowed. Add its callback URI to allowed_redirect_uris (see Callback destinations).
* Both URLs include the base path when Bifrost is served under one, for example https://bifrost.corp.example.com/bifrost.

A token issued through either hostname works on both, since every token carries the issuer URL.

> [!NOTE]
>
> client.mcp_external_client_url is a different setting. It is where an upstream identity provider sends the browser back when Bifrost itself signs in to an upstream MCP server. The Browser URL only affects sign-ins to Bifrost.

## Connecting a Client

With both or oauth enabled, point the MCP client at Bifrost's /mcp URL — for example https://bifrost.example.com/mcp. No key needs to be pasted into the client config.

1. The client hits /mcp, gets a 401, and discovers the authorization server.
2. It registers itself and opens a browser to the consent page.
3. The user chooses an identity (virtual key, session, or user).
4. The client receives a token and connects; aggregated tools become available.

When the access token expires, the client uses its refresh token to obtain a new one silently — the browser step happens only once.
