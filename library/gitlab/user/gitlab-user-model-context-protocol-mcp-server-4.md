---
title: "GitLab MCP server: Select tool groups (toolsets) (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server: Select tool groups (toolsets) (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-3.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-5.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server: Select tool groups (toolsets) (cont. 2).

## Select tool groups (toolsets) (cont. 2)

When you omit both headers, the server returns the default toolsets. If you omit the toolsets header
but set X-Gitlab-Enabled-Mcp-Server-Tools, the server returns only the tools you named, without any
default toolsets or meta tools.

Toolset names in the X-Gitlab-Enabled-Mcp-Server-Toolsets header are matched without regard to
case, so ci, CI, and Ci are all accepted.

An unrecognized toolset name in the header returns a 400 error.

If you also set X-Gitlab-Enabled-Mcp-Server-Tools, the server returns the union of both lists,
not the intersection. Setting both headers never returns fewer tools than either header alone.

```json
{
  "mcpServers": {
    "GitLab": {
      "type": "http",
      "url": "https://<gitlab.example.com>/api/v4/mcp",
      "headers": {
        "X-Gitlab-Enabled-Mcp-Server-Toolsets": "core,work_items"
      }
    }
  }
}
```

The way you set this header depends on how your client is configured. Check your client's
section on this page for its configuration format.

- Clients configured with a JSON object that accepts a headers key, including Cursor and
  Kiro: use the previous example.
- opencode uses a top-level mcp key and "type": "remote", so add a headers key to the
  server definition in Connect opencode to the GitLab MCP server.
- Claude Code, which is configured from the command line: pass --header.

  ```shell
  claude mcp add -s user --transport http GitLab https://<gitlab.example.com>/api/v4/mcp \
    --header "X-Gitlab-Enabled-Mcp-Server-Toolsets: core,work_items"
  ```

- Clients that connect through mcp-remote, including Claude Desktop and Zed: pass --header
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

## Select tool groups (toolsets) (cont. 3)

  On Windows, spaces inside args are not escaped when npx is invoked, which corrupts the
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
