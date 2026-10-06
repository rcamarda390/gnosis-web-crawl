---
title: "Gateway Authentication: Identity Modes at Consent"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Gateway Authentication: Identity Modes at Consent."
relates_to: ["bifrost-mcp-gateway-auth", "bifrost-mcp-gateway-auth-3"]
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Gateway Authentication: Identity Modes at Consent.

## Identity Modes at Consent

During the consent step, Bifrost shows the user how they can identify themselves. The page header names the connecting client — for example **"Claude Code wants to connect"** — and offers the modes available for your deployment:

<img src="https://mintcdn.com/bifrost/6nZqlee9NE3mBBjD/media/ui-oauth-consent.png?fit=max&auto=format&n=6nZqlee9NE3mBBjD&q=85&s=ad570da4b20dc5b4388bcd2f5c52fae6" alt="MCP OAuth consent page with identity options" width="3492" height="2191" data-path="media/ui-oauth-consent.png" />

| Mode | Binds the grant to | Availability |
| - | - | - |
| **Virtual key** | A virtual key you paste on the consent page | Always available |
| **Session** | A server-minted, anonymous session identity | Only when `enforce_auth_on_inference` is `false` |
| **User** | Your signed-in dashboard user | Requires SSO / SCIM |

* **Virtual key** carries the same governance (budgets, rate limits, tool scoping) the key already has — the JWT simply represents that key.
* **Session** is an anonymous identity for development and open deployments. It is unavailable once `enforce_auth_on_inference` is on.
* **User** binds the grant to the authenticated person, so per-user upstream tool authorizations unify under one identity.

<Info>
  **User mode requires SSO/SCIM** (enterprise). When no identity provider is configured, the consent page offers only virtual key and session modes.
</Info>

***

## Configuration

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Open **Config** and go to the **MCP** settings.
    2. Set **MCP Server Auth Mode** to `headers`, `both`, or `oauth`.
    3. When using `both` or `oauth`, set the **OAuth Server** settings: an **Issuer URL** (required, since otherwise the issuer would be derived from the unauthenticated request `Host` header), and the **Authorization Code** and **Access Token** lifetimes.
    4. Click **Save**.

           <img src="https://mintcdn.com/bifrost/6nZqlee9NE3mBBjD/media/ui-mcp-server-auth-mode.png?fit=max&auto=format&n=6nZqlee9NE3mBBjD&q=85&s=d26dda8648fc78e42d863c3dd082ee78" alt="MCP server auth mode and OAuth server settings" width="3492" height="2366" data-path="media/ui-mcp-server-auth-mode.png" />
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/config \
      -H "Content-Type: application/json" \
      -d '{
        "client_config": {
          "mcp_server_auth_mode": "both",
          "oauth2_server_config": {
            "issuer_url": "https://bifrost.example.com",
            "auth_code_ttl": 300,
            "access_token_ttl": 600
          }
        }
      }'
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "client": {
        "mcp_server_auth_mode": "oauth",
        "oauth2_server_config": {
          "issuer_url": "https://bifrost.example.com",
          "auth_code_ttl": 300,
          "access_token_ttl": 600,
          "disable_vk_identity": false
        }
      }
    }
    ```
