---
title: "GitLab MCP server"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-2.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated
- Status: Generally available

## GitLab MCP server (continued 1)

- Introduced as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment) in GitLab 18.3 [with feature flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named mcp_server and oauth_dynamic_client_registration. Disabled by default.
- Changed from experiment to [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) in GitLab 18.6. Feature flags [mcp_server](https://gitlab.com/gitlab-org/gitlab/-/issues/556448) and [oauth_dynamic_client_registration](https://gitlab.com/gitlab-org/gitlab/-/issues/555942) removed.
- Support for 2025-03-26 and 2025-06-18 MCP protocol specifications [added](https://gitlab.com/gitlab-org/gitlab/-/issues/581459) in GitLab 18.7.
- Support for the 2025-11-25 MCP protocol specification [added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/216219) in GitLab 18.7.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/590729) to a separate setting and [moved](https://gitlab.com/groups/gitlab-org/-/work_items/21183) from GitLab Premium to GitLab Free in GitLab 19.2.
- Toolset selection [added](https://gitlab.com/gitlab-org/gitlab/-/work_items/607755) in GitLab 19.5.
- duo_agent_platform toolset [included by default](https://gitlab.com/gitlab-org/gitlab/-/work_items/630992) in GitLab 19.5.
- Changed from [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) to [generally available](https://docs.gitlab.com/policy/development_stages_support.md#generally-available) in GitLab 19.5.
- duo_agent_platform toolset [listed only](https://gitlab.com/gitlab-org/gitlab/-/work_items/631747) when GitLab Duo Agent Platform is available for the user in GitLab 19.5.
- code_security tools [listed only](https://gitlab.com/gitlab-org/gitlab/-/work_items/629267) when the licensed feature behind each tool is available for the user in GitLab 19.5.
- orbit toolset [added](https://gitlab.com/gitlab-org/orbit/knowledge-graph/-/work_items/1294) in GitLab 19.6.

## GitLab MCP server (continued 2)

- Server instructions for GitLab Duo flows [added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/267999) in GitLab 19.6.

> [!warning]
> To provide feedback on this feature, leave a comment on [issue 630189](https://gitlab.com/gitlab-org/gitlab/-/issues/630189).

With the GitLab [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) server,
you can securely connect AI tools and applications to your GitLab instance.
AI assistants like Claude Desktop, Claude Code, Cursor, and other MCP-compatible tools
can then access your GitLab data and perform actions on your behalf.

The GitLab MCP server provides a standardized way for AI tools to:

- Access GitLab project information.
- Retrieve issue and merge request data.
- Interact with GitLab APIs securely.
- Perform GitLab-specific operations through AI assistants.

The GitLab MCP server supports [OAuth 2.0 Dynamic Client Registration](https://tools.ietf.org/html/rfc7591),
which enables AI tools to register themselves with your GitLab instance. When an AI tool connects to
your GitLab MCP server for the first time, it:

1. Registers itself as an OAuth application.
1. Requests authorization to access your GitLab data.
1. Receives an access token for secure API access.

For a click-through demo, see [GitLab Duo Agent Platform - GitLab MCP server](https://gitlab.navattic.com/gitlab-mcp-server).

## Prerequisites

- Allow access to the MCP server:
  - On GitLab.com, [for the top-level group](https://docs.gitlab.com/user/group/access_and_permissions.md#allow-access-to-the-mcp-server).
  - On GitLab Self-Managed and GitLab Dedicated, [for the instance](https://docs.gitlab.com/administration/settings/visibility_and_access_controls.md#allow-access-to-the-mcp-server).
