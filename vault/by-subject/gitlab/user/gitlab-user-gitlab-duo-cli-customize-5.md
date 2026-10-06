---
title: "Customize the GitLab Duo CLI: Install and manage plugins"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/customize
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Customize the GitLab Duo CLI: Install and manage plugins."
relates_to: ["gitlab-user-gitlab-duo-cli-customize", "gitlab-user-gitlab-duo-cli-customize-4", "gitlab-user-gitlab-duo-cli-customize-6"]
---

# Customize the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/customize · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Customize the GitLab Duo CLI: Install and manage plugins.

## Install and manage plugins

When you install a plugin, you choose a scope. The scope determines which configuration file the
GitLab Duo CLI updates, and who the installation applies to.

| Scope               | Configuration file                          | Use for                                                            |
|----------------------|----------------------------------------------|------------------------------------------------------------------------|
| `user` (default)     | `<config dir>/plugins.json`                 | Plugins for all your projects.                                       |
| `project`            | `.gitlab/duo/plugins.json` in the project   | Team-shared plugins. Commit this file to your repository.           |
| `local`              | `.gitlab/duo/plugins.local.json` in the project | Personal, per-project plugins. Add this file to your `.gitignore`. |

`<config dir>` is `~/.gitlab/duo` on Linux and macOS, or `%APPDATA%\GitLab\duo` on Windows.

To install a plugin from a registered marketplace:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin install <plugin>@<marketplace> [--scope user|project|local]
```

{{< /tab >}}

{{< tab title="duo" >}}

```shell
duo plugin install <plugin>@<marketplace> [--scope user|project|local]
```

{{< /tab >}}

{{< /tabs >}}

If you don't specify `--scope`, the GitLab Duo CLI uses the `user` scope.

For example:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin install my-plugin@my-marketplace
```

```shell
glab duo plugin install my-plugin@my-marketplace --scope project
```

{{< /tab >}}

{{< tab title="duo" >}}

```shell
duo plugin install my-plugin@my-marketplace
```

```shell
duo plugin install my-plugin@my-marketplace --scope project
```

{{< /tab >}}

{{< /tabs >}}

#### Enabled state after installation

## Install and manage plugins (cont. 1)

When you install a plugin, the GitLab Duo CLI records whether the plugin is enabled in the scope's
configuration file. To determine the initial state, the GitLab Duo CLI uses, in order of precedence:

1. Any enabled or disabled setting you previously recorded for the plugin in the target scope or a
   broader scope. For example, if you disabled a plugin, uninstalled it, and then reinstalled it, the plugin stays disabled.
1. The `defaultEnabled` value in the plugin's marketplace catalog entry.
1. The `defaultEnabled` value in the plugin's `plugin.json` manifest.

If none of these are set, the plugin is enabled.

#### List installed plugins

To list your installed plugins:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin list
```

{{< /tab >}}

{{< tab title="duo" >}}

```shell
duo plugin list
```

{{< /tab >}}

{{< /tabs >}}

Installed plugins are grouped by scope, and the list shows whether each plugin is enabled.

#### Enable or disable a plugin

When you enable, disable, or uninstall a plugin, you can identify it by its name alone. If the
same plugin name is installed from more than one marketplace, use the full `<plugin>@<marketplace>`
identifier.

To enable or disable an installed plugin:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin enable <plugin> [--scope user|project|local]
glab duo plugin disable <plugin> [--scope user|project|local]
```

{{< /tab >}}

{{< tab title="duo" >}}

```shell
duo plugin enable <plugin> [--scope user|project|local]
duo plugin disable <plugin> [--scope user|project|local]
```

{{< /tab >}}

{{< /tabs >}}

If you enable or disable a plugin at multiple scopes, the most specific scope takes precedence:
`local`, then `project`, then `user`.

#### Update a plugin

To update a plugin to the latest version available from its marketplace:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin update <plugin>@<marketplace>
```

{{< /tab >}}

{{< tab title="duo" >}}
