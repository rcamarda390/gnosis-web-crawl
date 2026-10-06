---
title: "GitLab MCP server: Select tool groups (toolsets) (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server: Select tool groups (toolsets) (cont. 1)."
relates_to: ["gitlab-user-model-context-protocol-mcp-server", "gitlab-user-model-context-protocol-mcp-server-2", "gitlab-user-model-context-protocol-mcp-server-4"]
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server: Select tool groups (toolsets) (cont. 1).

## Select tool groups (toolsets) (cont. 1)

- Clients configured with a JSON object that accepts a `headers` key, including Cursor and
  Kiro: use the previous example.
- opencode uses a top-level `mcp` key and `"type": "remote"`, so add a `headers` key to the
  server definition in [Connect opencode to the GitLab MCP server](#connect-opencode-to-the-gitlab-mcp-server).
- Claude Code, which is configured from the command line: pass `--header`.

  ```shell
  claude mcp add -s user --transport http GitLab https://<gitlab.example.com>/api/v4/mcp \
    --header "X-Gitlab-Enabled-Mcp-Server-Toolsets: core,work_items"
  ```

- Clients that connect through `mcp-remote`, including Claude Desktop and Zed: pass `--header`
  as an argument.

  ```json
  {
    "mcpServers": {
      "GitLab": {
        "command": "npx",
        "args": [
          "-y", "mcp-remote", "https://<gitlab.example.com>/api/v4/mcp",
          "--header", "X-Gitlab-Enabled-Mcp-Server-Toolsets: core,work_items"
        ]
      }
    }
  }
  ```

  On Windows, spaces inside `args` are not escaped when `npx` is invoked, which corrupts the
  header value. Put the value in an environment variable and omit the space after the colon:

  ```json
  {
    "mcpServers": {
      "GitLab": {
        "command": "npx",
        "args": [
          "-y", "mcp-remote", "https://<gitlab.example.com>/api/v4/mcp",
          "--header", "X-Gitlab-Enabled-Mcp-Server-Toolsets:${GITLAB_TOOLSETS}"
        ],
        "env": {
          "GITLAB_TOOLSETS": "core,work_items"
        }
      }
    }
  }
  ```

Other clients, including Gemini Code Assist and Gemini CLI, GitHub Copilot in VS Code, and
OpenAI Codex, use their own configuration formats. Check your client's documentation for how
to send a custom HTTP header.

## stdio transport with `mcp-remote`

Prerequisites:

- Install Node.js version 20 or later.

To configure the GitLab MCP server by using stdio transport, use this format:

- For the `"command":` parameter, if `npx` is installed locally instead of globally, provide the full path to `npx`.
- Replace `<gitlab.example.com>` with:
  - On GitLab Self-Managed, your GitLab instance URL.
  - On GitLab.com, `gitlab.com`.

```json
{
  "mcpServers": {
    "GitLab": {
      "command": "npx",
      "args": [
        "mcp-remote",
        "https://<gitlab.example.com>/api/v4/mcp"
      ]
    }
  }
}
```

## Connect Cursor to the GitLab MCP server

Cursor uses HTTP transport for direct connection without additional dependencies.
To configure the GitLab MCP server in Cursor:

1. In Cursor, go to **Settings** > **Cursor Settings** > **Tools & MCP**.
1. Under **Installed MCP Servers**, select **New MCP Server**.
1. Add this definition to the `mcpServers` key in the opened `mcp.json` file:
   - Replace `<gitlab.example.com>` with:
     - On GitLab Self-Managed, your GitLab instance URL.
     - On GitLab.com, `gitlab.com`.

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

1. Save the file, and wait for your browser to open the OAuth authorization page.

   If this does not happen, close and restart Cursor.
1. In your browser, review and approve the authorization request.

You can now start a new chat and ask a question depending on the [available tools](mcp_server_tools.md).

> [!warning]
> You're responsible for guarding against prompt injection when you use these tools.
> Exercise extreme caution or use MCP tools only on GitLab objects you trust.
