---
title: "GitLab MCP server: Select tool groups (toolsets)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server: Select tool groups (toolsets)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-2.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-4.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server: Select tool groups (toolsets).

## Select tool groups (toolsets)

To limit the tools returned by the GitLab MCP server to specific groups, configure the
X-Gitlab-Enabled-Mcp-Server-Toolsets HTTP header with a comma-separated list of toolset names.
For the full list of tools, see the [tools reference](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).

Available toolsets:

| Toolset | Included by default |
|---------|----------------------|
| meta | Always |
| core | Yes |
| merge_requests | Yes |
| work_items | Yes |
| repository | Yes |
| ci | Yes |
| duo_agent_platform | Yes, if GitLab Duo Agent Platform is available |
| wikis | No (opt-in) |
| code_security | No (opt-in) |
| orbit | No (opt-in) |

The duo_agent_platform tools are listed only when GitLab Duo Agent Platform is available for you.
This applies even when you request the toolset in the header or set the header to all.

On GitLab.com, both of the following must be true:

- You belong to a top-level group on the Premium or Ultimate plan that has GitLab Duo Agent Platform turned on,
  or you have GitLab Duo Agent Platform through GitLab credits.
- You are allowed to use GitLab Duo Agent Platform, for example, you have the required seat.

On GitLab Self-Managed and GitLab Dedicated, all of the following must be true:

- GitLab Duo is not set to Always off for the instance. With Off by default, the tools are listed
  so that groups that turn GitLab Duo on can use them.
- The instance has a license that includes GitLab Duo Agent Platform, or has GitLab credits.
- GitLab Duo Agent Platform is turned on for your organization.
- You are allowed to use GitLab Duo Agent Platform, for example, you have the required seat.

For more information, see the [GitLab Duo Agent Platform prerequisites](by-subject/gitlab/user/gitlab-user-duo-agent-platform.md)
and [how to turn GitLab Duo Agent Platform on or off](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md).

## Select tool groups (toolsets) (cont. 1)

When you have access to GitLab Duo Agent Platform, the GitLab MCP server also sends server
instructions when your client connects. The instructions tell your AI tool to propose a matching
GitLab Duo flow, and to confirm with you before it starts one. They also tell it to check that no
flow trigger already runs that flow. The server sends them even when
the header leaves out the duo_agent_platform toolset.

The code_security tools are listed only when the feature behind each tool is available for you.
This applies even when you request the toolset in the header or set the header to all.

- list_vulnerabilities, get_vulnerability, and save_vulnerability require the security dashboard.
- attach_scan_profile requires security scan profiles.

Both are Ultimate features. On GitLab.com, the tools are listed if you belong to at least one top-level group
on the Ultimate plan, including Ultimate trials. Access to a project in that group also counts.
On GitLab Self-Managed and GitLab Dedicated, the tools are listed if the instance license includes the feature.

The orbit toolset has one tool for each Orbit command, for example query_graph.
For more information, see [Orbit tools](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md).
The Orbit server sets the tool names, descriptions, and input schemas.
The tools are listed and run only when you meet the [Orbit requirements](https://docs.gitlab.com/orbit/).

Orbit tools are listed only when you request the orbit toolset or set the header to all.
Naming an Orbit tool in X-Gitlab-Enabled-Mcp-Server-Tools does not list it.

Listing a tool does not grant access. Each tool still checks your project and namespace permissions when called.

To include an opt-in toolset, add it to the header value explicitly. To request every toolset,
including all opt-in toolsets, set the header to all.
