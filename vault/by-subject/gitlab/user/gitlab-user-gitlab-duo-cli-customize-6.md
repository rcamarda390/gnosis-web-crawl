---
title: "Customize the GitLab Duo CLI: Install and manage plugins (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/customize
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Customize the GitLab Duo CLI: Install and manage plugins (cont. 2)."
relates_to: ["gitlab-user-gitlab-duo-cli-customize", "gitlab-user-gitlab-duo-cli-customize-5", "gitlab-user-gitlab-duo-cli-customize-7"]
---

# Customize the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/customize · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Customize the GitLab Duo CLI: Install and manage plugins (cont. 2).

## Install and manage plugins (cont. 2)

```shell
duo plugin update <plugin>@<marketplace>
```

{{< /tab >}}

{{< /tabs >}}

The update applies to all scopes where the plugin is installed.

#### Uninstall a plugin

To uninstall a plugin:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin uninstall <plugin> [--scope user|project|local]
```

{{< /tab >}}

{{< tab title="duo" >}}

```shell
duo plugin uninstall <plugin> [--scope user|project|local]
```

{{< /tab >}}

{{< /tabs >}}

Uninstalling removes the plugin from your configuration.

## Use an installed plugin

After you install and enable a plugin, the GitLab Duo CLI discovers everything the plugin
bundles the next time it starts:

- Skills become available the same way as other Agent Skills.
- Custom slash commands appear in the slash command menu. Built-in slash commands, Agent Skills
  slash commands, and your own custom slash commands take precedence over a plugin command with
  the same name.
- MCP servers are loaded alongside the MCP servers you have configured, and require
  [tool approval](../gitlab_duo/model_context_protocol/mcp_clients.md#configure-tool-approval) in
  the same way. To identify where a server comes from, the GitLab Duo CLI prefixes the server name
  with the plugin name.

## Create a marketplace

To create a marketplace, add a `marketplace.json` file at the root of a Git repository or a
local directory. For example:

```json
{
  "name": "my-marketplace",
  "owner": {
    "name": "Your Name"
  },
  "plugins": [
    {
      "name": "my-plugin",
      "source": "./plugins/my-plugin",
      "description": "A short description of the plugin."
    }
  ]
}
```

Each entry in `plugins` must set `source` to a path relative to the marketplace root, starting with
`./`.

## Create a plugin

A plugin is a directory that contains an optional `plugin.json` manifest and the extensions the
plugin bundles: skills, custom slash commands, and MCP servers.

The `plugin.json` manifest supports the following fields:

| Field             | Required | Description                                              |
|--------------------|----------|--------------------------------------------------------------|
| `name`             | Yes      | The plugin's name.                                            |
| `version`          | No       | The plugin's version.                                         |
| `description`      | No       | A short description of the plugin.                            |
| `defaultEnabled`   | No       | Whether the plugin is enabled by default when installed.      |

For example:

```json
{
  "name": "my-plugin",
  "version": "1.0.0",
  "description": "A short description of the plugin.",
  "defaultEnabled": true
}
```

For compatibility with existing community plugins, the GitLab Duo CLI also reads the manifest from
`.claude-plugin/plugin.json`.

To bundle extensions with your plugin:
