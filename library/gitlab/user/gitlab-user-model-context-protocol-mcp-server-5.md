---
title: "GitLab MCP server: Apply tool rules from a group or project"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server: Apply tool rules from a group or project."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-4.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-6.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server: Apply tool rules from a group or project.

## Apply tool rules from a group or project

- Tier: Premium, Ultimate

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/639265) in GitLab 19.7.

When [Always Deny enforcement](https://docs.gitlab.com/user/ai-governance/tool-governance.md#always-deny-enforcement) is on,
the tool list leaves out denied tools and annotates tools set to Always Ask.
By default, the list uses the rules of your default GitLab Duo namespace.

To use the rules of the group or project you work in, set the optional X-Gitlab-Namespace-Id
HTTP header to its full path. You can also use a group ID.
A number is read as a namespace ID, not a project ID, so use the full path for a project.
The rules of the group or project replace the rules of your default GitLab Duo namespace in the list.
For a project, the list uses the rules of the project and its top-level group.
For a subgroup, the list uses the rules of its top-level group.
Your client sets this header the same way as the header in select tool groups.

```json
{
  "mcpServers": {
    "GitLab": {
      "type": "http",
      "url": "https://<gitlab.example.com>/api/v4/mcp",
      "headers": {
        "X-Gitlab-Namespace-Id": "my-group/my-project"
      }
    }
  }
}
```

If the group or project does not exist or you cannot access it, the list uses your default GitLab Duo namespace.

The header changes only the tool list.
When you call a tool, the server checks the rules of the project or group named in the call.

## stdio transport with mcp-remote

Prerequisites:

- Install Node.js version 20 or later.

To configure the GitLab MCP server by using stdio transport, use this format:

- For the "command": parameter, if npx is installed locally instead of globally, provide the full path to npx.
- Replace <gitlab.example.com> with:
  - On GitLab Self-Managed, your GitLab instance URL.
  - On GitLab.com, gitlab.com.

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

1. In Cursor, go to Settings > Cursor Settings > Tools & MCP.
1. Under Installed MCP Servers, select New MCP Server.
1. Add this definition to the mcpServers key in the opened mcp.json file:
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

1. Save the file, and wait for your browser to open the OAuth authorization page.

   If this does not happen, close and restart Cursor.
1. In your browser, review and approve the authorization request.

You can now start a new chat and ask a question depending on the [available tools](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).

> [!warning]
> You're responsible for guarding against prompt injection when you use these tools.
> Exercise extreme caution or use MCP tools only on GitLab objects you trust.
