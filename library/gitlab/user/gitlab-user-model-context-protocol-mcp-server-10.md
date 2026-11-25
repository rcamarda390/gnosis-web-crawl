---
title: "GitLab MCP server: Reuse a single OAuth application (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server: Reuse a single OAuth application (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-9.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-11.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server: Reuse a single OAuth application (cont. 1).

## Reuse a single OAuth application (cont. 1)

- An MCP client that supports the following:
  - Pre-configured OAuth credentials
  - The clientId field in its configuration
- Have administrator access, if you create the application for the instance.
- Have the Owner role for the group, if you create the application for a group.

To create the OAuth application:

1. Create an OAuth application for an
   [instance](https://docs.gitlab.com/integration/oauth_provider.md#create-an-instance-wide-application),
   [group](https://docs.gitlab.com/integration/oauth_provider.md#create-a-group-owned-application), or
   [user](https://docs.gitlab.com/integration/oauth_provider.md#create-a-user-owned-application).
1. For the scopes, select mcp and clear the Confidential checkbox.
1. Save the application.
1. Configure your MCP client with the application ID, or give the application ID to the users who
   reuse the application. The application ID is the clientId. The configuration key varies by
   client, but is typically named clientId or client_id in the OAuth configuration of the
   GitLab MCP server, usually in an mcp.json file.

For instance and user applications, you can also use the
[REST API](https://docs.gitlab.com/api/applications.md#create-an-application) to create the application.
No REST API exists for group-owned applications, so you must use the group UI.

> [!note]
> The redirect URI registered on the OAuth application must exactly match the redirect URI
> your MCP client sends during the OAuth flow.
> Check your client's documentation for the redirect URI it uses.
> A single shared OAuth application cannot serve MCP clients that use different redirect URIs.
> If your users use MCP clients with different redirect URIs, create a separate shared OAuth application for each client type.

## Security considerations

Users who authenticate with the client ID must still complete the OAuth authorization
with their own GitLab credentials. They can access only the data they are permitted to.

GitLab does not verify which MCP client application presents the clientId.
If you create an OAuth application for a specific MCP client,
any other MCP client that supports pre-registration could use the same clientId to authenticate.
The clientId controls which OAuth application is used, not which client software is allowed.

Pre-registered applications created with the REST API do not enforce Proof Key for Code Exchange (PKCE).
PKCE defends against authorization code interception for public clients.

To enforce PKCE, verify that your MCP client sends code_challenge and code_challenge_method parameters during the OAuth flow.
GitLab accepts PKCE parameters for pre-registered applications, but does not require them.
