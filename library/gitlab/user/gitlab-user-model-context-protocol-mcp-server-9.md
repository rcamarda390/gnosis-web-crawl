---
title: "GitLab MCP server: Connect Zed to the GitLab MCP server"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server: Connect Zed to the GitLab MCP server."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-8.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-10.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server: Connect Zed to the GitLab MCP server.

## Connect Zed to the GitLab MCP server

Prerequisites:

- Install Node.js version 20 or later.
- Have Node.js available globally in the PATH environment variable (which -a node).

To configure the GitLab MCP server in Zed:

1. In Zed, open the Command Palette:
   - On macOS, press <kbd>Command</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>.
   - On Windows or Linux, press <kbd>Control</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>.
1. Type agent: open settings and press <kbd>Enter</kbd>.
1. In the Model Context Protocol (MCP) Servers section, select Add Server.
1. For the server URL in args, use https://<gitlab.example.com>/api/v4/mcp.
   - Replace <gitlab.example.com> with:
     - On GitLab Self-Managed, your GitLab instance URL.
     - On GitLab.com, gitlab.com.

   ```json
   {
     /// The name of your MCP server
     "GitLab": {
       /// The command which runs the MCP server
       "command": "npx",
       /// The arguments to pass to the MCP server
       "args": ["-y","mcp-remote@latest","https://<gitlab.example.com>/api/v4/mcp"],
       /// The environment variables to set
       "env": {}
     }
   }
   ```

1. Save the configuration.

   The OAuth authorization page should appear.
   If not, turn the GitLab toggle off and on again.

1. In your browser, review and approve the authorization request.

You can now start a new chat and ask a question depending on the [available tools](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).

> [!warning]
> You're responsible for guarding against prompt injection when you use these tools.
> Exercise extreme caution or use MCP tools only on GitLab objects you trust.

## Reuse a single OAuth application

- OAuth application creation through the Admin UI [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/245979) in GitLab 19.3.
- OAuth application creation through the group and user UI [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/247698) in GitLab 19.3.

When an MCP client connects to the GitLab MCP server,
it uses OAuth 2.0 Dynamic Client Registration (DCR)
to create a new OAuth application on your GitLab instance.

Whether you must reuse a single pre-registered OAuth application depends on the instance:

- On instances where an administrator turns off DCR, you must reuse a pre-registered OAuth
  application, because MCP clients cannot register applications automatically. For more information,
  see [Turn off OAuth dynamic client registration](https://docs.gitlab.com/administration/settings/account_and_limit_settings.md#turn-off-oauth-dynamic-client-registration).
- On all other instances, reusing a pre-registered OAuth application is optional. Reuse one to
  avoid the following issues with DCR:
  - On GitLab Self-Managed and GitLab Dedicated, many users, or clients that connect repeatedly,
    can create a large number of OAuth applications on the instance.
  - IP addresses rate-limit DCR requests to 10 registrations per hour. Users who share an
    egress IP address, such as a corporate network or VPN, can exceed this limit and
    fail to authenticate to the MCP server.

Every user still authorizes with OAuth and receives their own access token. A shared application
is the OAuth client identity, not a shared credential.

Create the OAuth application for one of the following scopes, depending on who reuses it:

- Instance: Shared by all users on the instance.
- Group: Shared by members of a group.
- User: For a user's own account.

Prerequisites:
