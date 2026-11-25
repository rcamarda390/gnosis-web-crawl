---
title: "Troubleshooting the GitLab MCP server: Error: 403 Forbidden tool result from start_duo_session"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Troubleshooting the GitLab MCP server: Error: 403 Forbidden tool result from start_duo_session."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-troubleshooting.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-troubleshooting-2.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-troubleshooting-4.md
---

# Troubleshooting the GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting the GitLab MCP server: Error: 403 Forbidden tool result from start_duo_session.

## Error: 403 Forbidden tool result from start_duo_session

You might get an error that states 403 Forbidden when you call the start_duo_session tool.
The MCP server returns 200 OK, and the tool result has isError: true with the following
message in the content field:

```plaintext
403 Forbidden
```

This issue occurs when you cannot run the flow in the project. start_duo_session always
starts the flow as a session that runs in a CI job, and you must have permission to run
that flow in the project.

To resolve this issue, do one of the following:

- If you do not have access to GitLab Duo Agent Platform, meet the
  [prerequisites for GitLab Duo Agent Platform](by-subject/gitlab/user/gitlab-user-duo-agent-platform.md).
- If you have the Reporter role or lower in the project, ask a project Owner or Maintainer
  for at least the Developer role.
- If foundational flows are turned off, ask a project Maintainer or Owner, or a top-level
  group Owner, to
  [turn on foundational flows](https://docs.gitlab.com/user/duo_agent_platform/flows/foundational_flows/_index.md#turn-foundational-flows-on-or-off).
- If the flow is in beta, ask a top-level group Owner to
  [turn on beta and experimental features](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md).

If you do not use GitLab Duo Agent Platform, you can hide its tools from your MCP client.
If your client supports custom headers, send the X-Gitlab-Enabled-Mcp-Server-Toolsets header
with a list that does not include duo_agent_platform. For more information, see
[select tool groups (toolsets)](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md).

## Troubleshoot the GitLab MCP Server in Cursor

1. In Cursor, to open the Output view, do one of the following:
   - Go to View > Output.
   - In macOS, press <kbd>Command</kbd>+<kbd>Shift</kbd>+<kbd>U</kbd>.
   - In Windows or Linux, press <kbd>Control</kbd>+<kbd>Shift</kbd>+<kbd>U</kbd>.
1. In the Output view, select MCP:SERVERNAME. The name depends on the MCP configuration value. The example with GitLab results in MCP: user-GitLab.
1. When reporting bugs, copy the output into the issue template logs section.

## Troubleshoot the GitLab MCP Server on the CLI with mcp-remote

1. Install [Node.js](https://nodejs.org/en/download) version 20 or later.
1. To test the exact same command as the IDEs and desktop clients:
   1. Extract the MCP configuration.
   1. Assemble the npx command string into one line.
   1. Run the command string.

   ```shell
   rm -rf ~/.mcp-auth/mcp-remote*

   npx -y mcp-remote@latest https://gitlab.example.com/api/v4/mcp --static-oauth-client-metadata '{"scope": "mcp"}'
   ```

1. Add the --debug parameter to log more verbose output:

   ```shell
   rm -rf ~/.mcp-auth/mcp-remote*

   npx -y mcp-remote@latest https://gitlab.example.com/api/v4/mcp --static-oauth-client-metadata '{"scope": "mcp"}' --debug
   ```

1. Optional. Run the mcp-remote-client executable directly.

   ```shell
   rm -rf ~/.mcp-auth/mcp-remote*

   npx -p mcp-remote@latest mcp-remote-client https://gitlab.example.com/api/v4/mcp --static-oauth-client-metadata '{"scope": "mcp"}'
   ```

1. Optional. If you encounter version-specific bugs, pin the version of the mcp-remote module to a specific version. For example, use mcp-remote@0.1.26 to pin the version to 0.1.26.

   > [!note]
   > For security reasons, you should not pin versions if possible.

## Troubleshoot GitLab MCP Server with Claude Desktop

Verify the installed [Node.js](https://nodejs.org/en/download) versions. Claude Desktop requires Node.js version 20 or later.

```shell
for n in $(which -a node); do echo "$n" && $n -v; done
```

## Delete MCP authentication caches

The MCP authentication is heavily cached locally. While troubleshooting, you might encounter false positives. To prevent these, delete the cache directory during troubleshooting:

```shell
rm -rf ~/.mcp-auth/mcp-remote*
```
