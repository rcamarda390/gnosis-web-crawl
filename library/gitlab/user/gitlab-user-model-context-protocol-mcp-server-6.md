---
title: "GitLab MCP server: Connect Amazon Q Developer to the GitLab MCP server"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server: Connect Amazon Q Developer to the GitLab MCP server."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-5.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-7.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server: Connect Amazon Q Developer to the GitLab MCP server.

## Connect Amazon Q Developer to the GitLab MCP server

Amazon Q Developer uses stdio transport through the mcp-remote proxy.
You configure the server in a form rather than in a JSON file.

Prerequisites:

- Install Node.js version 20 or later.

To configure the GitLab MCP server in Amazon Q Developer:

1. In the Amazon Q panel, go to the MCP server settings and add a server.
1. Complete the form:
   - For Scope, select Global to use the server everywhere, or
     This workspace to limit it to one workspace.
   - For Name, enter gitlab.
   - For Transport, select stdio.
   - For Command, enter npx. If npx is installed locally instead of globally,
     provide the full path to npx.
   - For Arguments, add three separate arguments: -y, mcp-remote, and
     https://<gitlab.example.com>/api/v4/mcp. Replace <gitlab.example.com> with:
     - On GitLab Self-Managed, your GitLab instance URL.
     - On GitLab.com, gitlab.com.
   - For Timeout, enter 60.
1. Save the configuration.
1. In your browser, review and approve the authorization request.

Do not pin mcp-remote to a specific version. Pinning was a workaround for how the
OAuth scope was requested, and the server now defaults that scope during dynamic client
registration. A pinned proxy also misses upstream fixes.

You can now start a new chat and ask a question depending on the [available tools](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).

> [!warning]
> You're responsible for guarding against prompt injection when you use these tools.
> Exercise extreme caution or use MCP tools only on GitLab objects you trust.

## Connect Claude Code to the GitLab MCP server

Claude Code uses HTTP transport for direct connection without additional dependencies.
To configure the GitLab MCP server in Claude Code:

1. In your terminal, add the GitLab MCP server with the CLI:
   - Replace <gitlab.example.com> with:
     - On GitLab Self-Managed, your GitLab instance URL.
     - On GitLab.com, gitlab.com.

   ```shell
   claude mcp add -s user --transport http GitLab https://<gitlab.example.com>/api/v4/mcp
   ```

   The -s user scope makes the server available in every project. Without it, the server
   is added at local scope and is available only in the directory where you ran the command.

   If you have already configured a GitLab MCP server, claude mcp add does not overwrite it.
   List your existing servers and check which scope the GitLab entry uses:

   ```shell
   claude mcp list
   ```

   Remove the existing entry at that scope, then add it again. Entries added by following
   earlier versions of these instructions are at local scope, because no -s flag was
   given, and a local entry takes precedence over a user entry with the same name.

   ```shell
   claude mcp remove GitLab -s local
   ```

1. Start Claude Code:

   ```shell
   claude
   ```

1. Authenticate with the GitLab MCP server:
   - In the chat, type /mcp.
   - From the list, select your GitLab server.
   - In your browser, review and approve the authorization request.

1. Optional. To verify the connection, type /mcp again.
   Your GitLab server should appear as connected.

You can now start a new chat and ask a question depending on the [available tools](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).

> [!warning]
> You're responsible for guarding against prompt injection when you use these tools.
> Exercise extreme caution or use MCP tools only on GitLab objects you trust.
