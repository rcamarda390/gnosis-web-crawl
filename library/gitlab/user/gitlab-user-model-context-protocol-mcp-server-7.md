---
title: "GitLab MCP server: Connect Claude Desktop to the GitLab MCP server"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server: Connect Claude Desktop to the GitLab MCP server."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-6.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-8.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server: Connect Claude Desktop to the GitLab MCP server.

## Connect Claude Desktop to the GitLab MCP server

Prerequisites:

- Install Node.js version 20 or later.
- Have Node.js available globally in the PATH environment variable (which -a node).

To configure the GitLab MCP server in Claude Desktop:

1. Open Claude Desktop.
1. Edit the configuration file. You can do either of the following:
   - In Claude Desktop, go to Settings > Developer > Edit Config.
   - On macOS, open the ~/Library/Application Support/Claude/claude_desktop_config.json file.
1. Add this entry for the GitLab MCP server, editing as needed:
   - For the "command": parameter, if npx is installed locally instead of globally, provide the full path to npx.
   - Replace <gitlab.example.com> with:
     - On GitLab Self-Managed, your GitLab instance URL.
     - On GitLab.com, GitLab.com.

   ```json
   {
     "mcpServers": {
       "GitLab": {
         "command": "npx",
         "args": [
           "-y",
           "mcp-remote",
           "https://<gitlab.example.com>/api/v4/mcp"
         ]
       }
     }
   }
   ```

1. Save the configuration and restart Claude Desktop.
1. On first connect, Claude Desktop opens a browser window for OAuth. Review and approve the request.
1. Go to Settings > Developer and verify the new GitLab MCP configuration.
1. Go to Settings > Connectors and inspect the connected GitLab MCP server.

You can now start a new chat and ask a question depending on the [available tools](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).

> [!warning]
> You're responsible for guarding against prompt injection when you use these tools.
> Exercise extreme caution or use MCP tools only on GitLab objects you trust.

## Connect Gemini Code Assist and Gemini CLI to the GitLab MCP server

Gemini Code Assist and Gemini CLI use HTTP transport
for direct connection without additional dependencies.
To configure the GitLab MCP server in Gemini Code Assist or Gemini CLI:

1. Edit ~/.gemini/settings.json and add the GitLab MCP server.
   - Replace <gitlab.example.com> with:
     - On GitLab Self-Managed, your GitLab instance URL.
     - On GitLab.com, gitlab.com.

   ```json
   {
     "mcpServers": {
       "GitLab": {
         "httpUrl": "https://<gitlab.example.com>/api/v4/mcp"
       }
     }
   }
   ```

1. In Gemini Code Assist or Gemini CLI, run the /mcp auth GitLab command.

   The OAuth authorization page should appear.
   Otherwise, restart Gemini Code Assist or Gemini CLI.

1. In your browser, review and approve the authorization request.

You can now start a new chat and ask a question depending on the [available tools](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).

> [!warning]
> You're responsible for guarding against prompt injection when you use these tools.
> Exercise extreme caution or use MCP tools only on GitLab objects you trust.

## Connect GitHub Copilot in VS Code to the GitLab MCP server

GitHub Copilot uses HTTP transport for direct connection without additional dependencies.
To configure the GitLab MCP server in GitHub Copilot in VS Code:

1. In VS Code, open the Command Palette:
   - On macOS, press <kbd>Command</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>.
   - On Windows or Linux, press <kbd>Control</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>.
1. Type MCP: Add Server and press <kbd>Enter</kbd>.
1. For the server type, select HTTP.
1. For the server URL, enter https://<gitlab.example.com>/api/v4/mcp.
   - Replace <gitlab.example.com> with:
     - On GitLab Self-Managed, your GitLab instance URL.
     - On GitLab.com, gitlab.com.
1. For the server ID, enter GitLab.
1. Save the configuration globally or in the vscode/mcp.json workspace.

   The OAuth authorization page should appear.
   Otherwise, open the Command Palette and search for MCP: List Servers
   to check the status or restart the server.

1. In your browser, review and approve the authorization request.

You can now start a new chat and ask a question depending on the [available tools](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).

> [!warning]
> You're responsible for guarding against prompt injection when you use these tools.
> Exercise extreme caution or use MCP tools only on GitLab objects you trust.
