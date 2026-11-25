---
title: "GitLab Duo Agent Platform context: Manage context exclusions"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/context
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agent Platform context: Manage context exclusions."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-context.md
---

# GitLab Duo Agent Platform context

> Source: https://docs.gitlab.com/user/duo_agent_platform/context · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agent Platform context: Manage context exclusions.

## Manage context exclusions

- Tier: Premium, Ultimate

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/17124) in GitLab 18.2 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named use_duo_context_exclusion. Disabled by default.
- Changed to beta in GitLab 18.4.
- Enabled by default in GitLab 18.5.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/589801) in GitLab 18.10. Feature flag use_duo_context_exclusion removed.

Use context exclusions to reduce the exposure of sensitive information, like password and configuration files.

Context exclusions apply to code suggestions and chat, where GitLab Duo controls which files are read.
When an agent runs, context exclusions are best-effort only. For more information, see
context exclusion limitations.

Prerequisites:

- The Maintainer or Owner role for the project.

To specify content that GitLab Duo excludes:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > General.
1. Under GitLab Duo, in the GitLab Duo context exclusions section, select Manage exclusions.
1. Specify which project files and directories are excluded from GitLab Duo context, and select Save exclusions.
1. Optional. To delete an existing exclusion, select Delete for the appropriate exclusion.
1. Select Save changes.

### Size limit for exclusions

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/265774) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named duo_context_exclusion_settings_size_limit. Disabled by default.
- Enabled on GitLab.com in GitLab 19.6.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

The exclusions for a project can be up to 64 KiB in total.

## Context exclusion limitations

| Tool or environment | Limitation |
|---------------------|------------|
| Agent shell commands | Exclusions do not apply to shell commands. |
| grep tool | The tool might return content from excluded files. |
| Case-insensitive file systems, like the defaults on Windows and macOS | A path with different capitalization might not match an exclusion. |
| get_merge_request tool in the [GitLab MCP server](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) | The tool might return commit diffs that include content from excluded files. The server does not check for exclusions when it fetches diffs. |
| add_commit tool in the GitLab MCP server | The move action does not apply the exclusion check to the source path. An agent with push access could move an excluded file to a non-excluded path and then read it. |

The GitLab MCP server limitations are tracked in
[issue 628141](https://gitlab.com/gitlab-org/gitlab/-/work_items/628141).
To protect sensitive information, review which tools and permissions you grant to MCP clients that access sensitive projects.

## Related topics

- [Customize GitLab Duo Agent Platform](by-subject/gitlab/user/gitlab-user-duo-agent-platform-customize.md)
- [Model Context Protocol](by-subject/gitlab/user/gitlab-user-gitlab-duo-model-context-protocol.md)
- [MCP clients](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_clients.md)
- [GitLab Orbit](https://docs.gitlab.com/orbit/)
