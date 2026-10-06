---
title: "Customize the GitLab Duo CLI: Register a marketplace"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/customize
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Customize the GitLab Duo CLI: Register a marketplace."
relates_to: ["gitlab-user-gitlab-duo-cli-customize", "gitlab-user-gitlab-duo-cli-customize-3", "gitlab-user-gitlab-duo-cli-customize-5"]
---

# Customize the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/customize · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Customize the GitLab Duo CLI: Register a marketplace.

## Register a marketplace

Before you can install a plugin, you must register the marketplace that contains it.

The first time you use plugins, the GitLab Duo CLI automatically registers the official GitLab
marketplace, [`gitlab-duo-plugins`](https://gitlab.com/gitlab-org/ai/gitlab-duo-plugins).
If you remove this marketplace, the GitLab Duo CLI does not register it again.

To register a marketplace:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin marketplace add <source>
```

{{< /tab >}}

{{< tab title="duo" >}}

```shell
duo plugin marketplace add <source>
```

{{< /tab >}}

{{< /tabs >}}

`<source>` is one of the following:

| Source type      | Format                                                                                     | Example                                          |
|-------------------|---------------------------------------------------------------------------------------------|---------------------------------------------------|
| Git repository    | A URL that `git clone` accepts. Optionally append `#<ref>` to pin a branch or tag.          | `https://gitlab.com/group/marketplace.git#stable` |
| Local directory   | An absolute or relative path. `~` is expanded to your home directory.                       | `~/marketplaces/internal`                        |

For example:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin marketplace add https://gitlab.com/example-group/example-marketplace.git
```

```shell
glab duo plugin marketplace add ~/marketplaces/internal
```

{{< /tab >}}

{{< tab title="duo" >}}

```shell
duo plugin marketplace add https://gitlab.com/example-group/example-marketplace.git
```

```shell
duo plugin marketplace add ~/marketplaces/internal
```

{{< /tab >}}

{{< /tabs >}}

The GitLab Duo CLI identifies the marketplace by the `name` field in its `marketplace.json` file.

#### Automatically update plugins from a marketplace

## Register a marketplace (cont. 1)

To automatically update the plugins you install from a marketplace, register the marketplace with
the `--auto-update` option:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin marketplace add <source> --auto-update
```

{{< /tab >}}

{{< tab title="duo" >}}

```shell
duo plugin marketplace add <source> --auto-update
```

{{< /tab >}}

{{< /tabs >}}

When the GitLab Duo CLI starts, it updates the plugins you installed from this marketplace in the
background, without confirmation. When a plugin is updated, the GitLab Duo CLI prompts you to
restart to load the new version.

#### List registered marketplaces

To list the marketplaces you've registered:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin marketplace list
```

{{< /tab >}}

{{< tab title="duo" >}}

```shell
duo plugin marketplace list
```

{{< /tab >}}

{{< /tabs >}}

For each marketplace, the GitLab Duo CLI displays:

- The marketplace source.
- When the marketplace was last updated.
- The number of plugins the marketplace has.
- Whether automatic updates are enabled for the marketplace.

#### List available marketplace plugins

To list the plugins a marketplace offers:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin marketplace show <name>
```

{{< /tab >}}

{{< tab title="duo" >}}

```shell
duo plugin marketplace show <name>
```

{{< /tab >}}

{{< /tabs >}}

For each plugin, the GitLab Duo CLI displays the version, description, and where the plugin is
installed, if anywhere.

#### Update a marketplace

To refresh a marketplace's catalog from its source:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin marketplace update <name>
```

{{< /tab >}}

{{< tab title="duo" >}}

```shell
duo plugin marketplace update <name>
```

{{< /tab >}}

{{< /tabs >}}

#### Remove a marketplace

To remove a registered marketplace:

{{< tabs >}}

{{< tab title="glab" >}}

```shell
glab duo plugin marketplace remove <name>
```

{{< /tab >}}

## Register a marketplace (cont. 2)

{{< tab title="duo" >}}

```shell
duo plugin marketplace remove <name>
```

{{< /tab >}}

{{< /tabs >}}

> [!warning]
> Removing a marketplace also uninstalls all plugins that you installed from it.
