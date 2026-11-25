---
title: "GitLab MCP server: Connect Kiro IDE and CLI to the GitLab MCP server"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server: Connect Kiro IDE and CLI to the GitLab MCP server."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-7.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-9.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server: Connect Kiro IDE and CLI to the GitLab MCP server.

## Connect Kiro IDE and CLI to the GitLab MCP server

Kiro IDE and CLI use HTTP transport for direct connection without additional dependencies.
To configure the GitLab MCP server in Kiro IDE or CLI:

1. Edit ~/.kiro/settings/mcp.json and add the GitLab MCP server.
   - Replace <gitlab.example.com> with:
     - On GitLab Self-Managed, your GitLab instance URL.
     - On GitLab.com, gitlab.com.

   ```json
   {
     "mcpServers": {
       "GitLab": {
         "type": "http",
         "url": "https://<gitlab.example.com>/api/v4/mcp"
       }
     }
   }
   ```

1. Save the configuration.

   The OAuth authorization page should appear.
   Otherwise, open Kiro CLI and run the /mcp command.

1. In your browser, review and approve the authorization request.

You can now start a new chat and ask a question depending on the [available tools](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).

> [!warning]
> You're responsible for guarding against prompt injection when you use these tools.
> Exercise extreme caution or use MCP tools only on GitLab objects you trust.

## Connect OpenCode to the GitLab MCP server

OpenCode uses HTTP transport for direct connection without additional dependencies.
To configure the GitLab MCP server in OpenCode:

1. Add this definition to the mcp key in your ~/.config/opencode/opencode.json file:
   - Replace <gitlab.example.com> with:
     - On GitLab Self-Managed, your GitLab instance URL.
     - On GitLab.com, gitlab.com.

   ```json
   {
     "mcp": {
       "gitlab-mcp": {
         "type": "remote",
         "url": "https://<gitlab.example.com>/api/v4/mcp",
         "enabled": true
       }
     }
   }
   ```

1. Save the file.
1. Authenticate with the GitLab MCP server:

   ```shell
   opencode mcp auth gitlab-mcp
   ```

1. In your browser, review and approve the authorization request.

You can now start a new chat and ask a question depending on the [available tools](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).

> [!warning]
> You're responsible for guarding against prompt injection when you use these tools.
> Exercise extreme caution or use MCP tools only on GitLab objects you trust.

## Connect OpenAI Codex to the GitLab MCP server

OpenAI Codex uses HTTP transport for direct connection without additional dependencies.
To configure the GitLab MCP server in OpenAI Codex:

1. In your terminal, add the GitLab MCP server with the CLI:
   - Replace <gitlab.example.com> with:
     - On GitLab Self-Managed, your GitLab instance URL.
     - On GitLab.com, gitlab.com.

   ```shell
   codex mcp add GitLab --url "https://<gitlab.example.com>/api/v4/mcp"
   ```

1. Edit ~/.codex/config.toml and, in the [features] section,
   enable the rmcp_client feature flag.

   ```toml
   [features]
   "rmcp_client" = true

   [mcp_servers.GitLab]
   url = "https://<gitlab.example.com>/api/v4/mcp"
   ```

1. Run the login flow and authenticate with the GitLab instance.

   ```shell
   codex mcp login GitLab
   ```

1. In your browser, review and approve the authorization request.

You can now start a new chat and ask a question depending on the [available tools](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).

> [!warning]
> You're responsible for guarding against prompt injection when you use these tools.
> Exercise extreme caution or use MCP tools only on GitLab objects you trust.
