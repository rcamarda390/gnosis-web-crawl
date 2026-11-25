---
title: "Customize the GitLab Duo CLI: Register a marketplace"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/customize
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Customize the GitLab Duo CLI: Register a marketplace."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize-3.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize-5.md
---

# Customize the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/customize · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the GitLab Duo CLI: Register a marketplace.

## Register a marketplace

Before you can install a plugin, you must register the marketplace that contains it.

The first time you use plugins, the GitLab Duo CLI automatically registers the official GitLab
marketplace, [gitlab-duo-plugins](https://gitlab.com/gitlab-org/ai/gitlab-duo-plugins).
If you remove this marketplace, the GitLab Duo CLI does not register it again.
If your organization blocks this marketplace, the GitLab Duo CLI does not register it.

To register a marketplace:

glab:

```shell
glab duo plugin marketplace add <source>
```

duo:

```shell
duo plugin marketplace add <source>
```

<source> is one of the following:

| Source type      | Format                                                                                     | Example                                          |
|-------------------|---------------------------------------------------------------------------------------------|---------------------------------------------------|
| Git repository    | A URL that git clone accepts. Optionally append #<ref> to pin a branch or tag.          | https://gitlab.com/group/marketplace.git#stable |
| Local directory   | An absolute or relative path. ~ is expanded to your home directory.                       | ~/marketplaces/internal                        |

For example:

glab:

```shell
glab duo plugin marketplace add https://gitlab.com/example-group/example-marketplace.git
```

```shell
glab duo plugin marketplace add ~/marketplaces/internal
```

duo:

```shell
duo plugin marketplace add https://gitlab.com/example-group/example-marketplace.git
```

```shell
duo plugin marketplace add ~/marketplaces/internal
```

The GitLab Duo CLI identifies the marketplace by the name field in its marketplace.json file.

#### Automatically update plugins from a marketplace

To automatically update the plugins you install from a marketplace, register the marketplace with
the --auto-update option:

glab:

```shell
glab duo plugin marketplace add <source> --auto-update
```

duo:

## Register a marketplace (cont. 1)

```shell
duo plugin marketplace add <source> --auto-update
```

When the GitLab Duo CLI starts, it updates the plugins you installed from this marketplace in the
background, without confirmation. When a plugin is updated, the GitLab Duo CLI prompts you to
restart to load the new version.

#### List registered marketplaces

To list the marketplaces you've registered:

glab:

```shell
glab duo plugin marketplace list
```

duo:

```shell
duo plugin marketplace list
```

For each marketplace, the GitLab Duo CLI displays:

- The marketplace source.
- When the marketplace was last updated.
- The number of plugins the marketplace has.
- Whether automatic updates are enabled for the marketplace.

#### List available marketplace plugins

To list the plugins a marketplace offers:

glab:

```shell
glab duo plugin marketplace show <name>
```

duo:

```shell
duo plugin marketplace show <name>
```

For each plugin, the GitLab Duo CLI displays the version, description, and where the plugin is
installed, if anywhere.

#### Update a marketplace

To refresh a marketplace's catalog from its source:

glab:

```shell
glab duo plugin marketplace update <name>
```

duo:

```shell
duo plugin marketplace update <name>
```

#### Remove a marketplace

To remove a registered marketplace:

glab:

```shell
glab duo plugin marketplace remove <name>
```

duo:

```shell
duo plugin marketplace remove <name>
```

> [!warning]
> Removing a marketplace also uninstalls all plugins that you installed from it.
