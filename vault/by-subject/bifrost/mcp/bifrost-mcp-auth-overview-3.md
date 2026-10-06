---
title: "MCP Authentication: Flow mode and access rules"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use MCP Authentication: Flow mode and access rules."
relates_to: ["bifrost-mcp-auth-overview", "bifrost-mcp-auth-overview-2", "bifrost-mcp-auth-overview-4"]
---

# MCP Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use MCP Authentication: Flow mode and access rules.

## Flow mode and access rules

When Bifrost mints an auth flow (the URL surfaced in `mcp_auth_required`), the identity mode picked at that moment is **stamped onto the flow row** and frozen for the flow's lifetime. The stamped mode controls who can open the resulting URL, whether the URL can carry a temp token, and whether a dashboard login is required to complete it.

| Flow mode | Who can open the URL | Temp token in URL fragment | Login required to complete? |
| - | - | - | - |
| `user` | Only the bound SSO user (others get `403`) | **Never** — mint is skipped | Yes, always |
| `vk` | Anyone holding the URL | If `mcp_enable_temp_token_auth=true` | No if temp token present; otherwise yes |
| `session` | Anyone holding the URL | If `mcp_enable_temp_token_auth=true` | No if temp token present; otherwise yes |

* **User-mode flows** are tied to one signed-in user. This includes the case where the original request used a **user-owned VK** — Bifrost auto-promotes the VK's owner onto the context, so the flow ends up bound to that user rather than the VK. Forwarding the URL to a colleague doesn't help — they'll be redirected through SSO login and then hit a `403` because the flow is bound to a different user. Use user-mode when each end-user must authenticate to the upstream MCP as themselves.
* **VK-mode and session-mode flows** treat the URL itself as the capability. Whoever holds the URL can complete the flow and the credential is bound to that VK / session ID. This is intentional — those identities are usually scoped to one integration or test harness, and the flow URL is forwarded to whoever will actually click it. A VK only lands in vk-mode when it is **not** owned by a user; user-owned VKs always promote to user-mode.

## The `mcp_enable_temp_token_auth` toggle

By default Bifrost does **not** mint temp tokens for any flow. VK/session flow URLs still work, but completing them requires the visiting browser to already have a dashboard session. Turn the toggle on to let anonymous browsers complete VK/session flows via a short-lived `#t=<temp-token>` URL fragment (15-minute TTL; fragments never reach server logs because they're not sent in the request line).

User-mode flows ignore the toggle — they always require SSO login.

<Tabs>
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-toggle-temp-token.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=d941adfe6727061420111d0d8d54e940" alt="MCP Config Toggle Allow Temp Token Auth" width="3492" height="2368" data-path="media/ui-mcp-toggle-temp-token.png" />
    </Frame>

    1. Navigate to **MCP Gateway → MCP Settings** in the sidebar
    2. Toggle **Allow Temp Token Auth Links** on
    3. Click **Save Changes**
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/config \
      -H "Content-Type: application/json" \
      -d '{
        "client_config": {
          "mcp_enable_temp_token_auth": true
        }
      }'
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "client": {
        "mcp_enable_temp_token_auth": true
      }
    }
    ```
  </Tab>
</Tabs>

When the toggle is off (the default), a VK/session flow URL has no `#t=…` fragment and the visitor needs an active Bifrost dashboard session to complete the page.

***
