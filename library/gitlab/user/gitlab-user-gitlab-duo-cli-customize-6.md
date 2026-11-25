---
title: "Customize the GitLab Duo CLI: Use an installed plugin"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/customize
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Customize the GitLab Duo CLI: Use an installed plugin."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize-5.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize-7.md
---

# Customize the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/customize · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the GitLab Duo CLI: Use an installed plugin.

## Use an installed plugin

After you install and enable a plugin, the GitLab Duo CLI discovers everything the plugin
bundles the next time it starts:

- Skills become available the same way as other Agent Skills.
- Custom slash commands appear in the slash command menu. Built-in slash commands, Agent Skills
  slash commands, and your own custom slash commands take precedence over a plugin command with
  the same name.
- MCP servers are loaded alongside the MCP servers you have configured, and require
  [tool approval](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_clients.md#configure-tool-approval) in
  the same way. To identify where a server comes from, the GitLab Duo CLI prefixes the server name
  with the plugin name.

## Control plugins for your organization

- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/releases/v10.4.0) in GitLab Duo CLI 10.4.0, during the GitLab 19.6 release.

System administrators can control which marketplaces and plugins users can use.
To do this, add plugins settings to the [managed settings file](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings.md).

| Setting                  | Description |
|--------------------------|-------------|
| allowedMarketplaces    | Marketplaces users can register and install plugins from. If not set, users can use any marketplace. If set to [], users can't use any marketplace. |
| blockedMarketplaces    | Marketplaces users can't register or install plugins from. |
| additionalMarketplaces | Marketplaces registered for every user, by name and source. Users can't remove them or change their source. These marketplaces must also pass the allowedMarketplaces and blockedMarketplaces rules. |
| enabledPlugins         | Plugins to require or block, identified as <plugin>@<marketplace>. Set to true to automatically install and enable a plugin from a marketplace in additionalMarketplaces. Set to false to block a plugin. |
| trustMessage           | A message the GitLab Duo CLI shows to users when they install a plugin. |

Users can set allowedMarketplaces, blockedMarketplaces, and enabledPlugins in their own
[settings file](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings.md) to add restrictions.
They can't remove restrictions set in the managed settings file.

For example:
