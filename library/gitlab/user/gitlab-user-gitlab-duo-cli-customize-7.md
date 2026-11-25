---
title: "Customize the GitLab Duo CLI: Control plugins for your organization (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/customize
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Customize the GitLab Duo CLI: Control plugins for your organization (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize-6.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize-8.md
---

# Customize the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/customize · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the GitLab Duo CLI: Control plugins for your organization (cont. 1).

## Control plugins for your organization (cont. 1)

```json
{
  "plugins": {
    "allowedMarketplaces": [
      { "source": "hostPattern", "hostPattern": "^gitlab\\.example\\.com$" }
    ],
    "blockedMarketplaces": [
      { "source": "url", "url": "https://gitlab.example.com/sandbox/marketplace.git" }
    ],
    "additionalMarketplaces": {
      "example-tools": {
        "source": { "source": "url", "url": "https://gitlab.example.com/tools/marketplace.git" }
      }
    },
    "enabledPlugins": {
      "code-review@example-tools": true,
      "deploy@example-tools": false
    },
    "trustMessage": "Install only plugins your security team has approved."
  }
}
```

#### Match marketplaces

In allowedMarketplaces and blockedMarketplaces, each rule matches a marketplace by its source,
not by its name:

| Rule          | Matches                                                         | Example |
|---------------|-----------------------------------------------------------------|---------|
| url         | One Git repository URL or local path.                           | { "source": "url", "url": "https://gitlab.example.com/tools/marketplace.git" } |
| hostPattern | A regular expression on the host of a Git repository URL.       | { "source": "hostPattern", "hostPattern": "^gitlab\\.example\\.com$" } |
| pathPattern | A regular expression on the full path of a local marketplace.   | { "source": "pathPattern", "pathPattern": "^/opt/marketplaces/" } |

Patterns match anywhere in the value.
For example, gitlab\.example\.com also matches gitlab.example.com.other.net.
To match an exact host, start the pattern with ^ and end it with $.

#### Policy enforcement

When the GitLab Duo CLI starts, it:

- Registers and updates the marketplaces in additionalMarketplaces.
- Installs the plugins set to true in enabledPlugins.
- Does not load plugins that are blocked, or that come from a marketplace that is not allowed,
  even if they were installed earlier.

## Control plugins for your organization (cont. 2)

The same rules apply when users register, update, or remove marketplaces, and when they install
or update plugins.
If the policy does not allow the action, the GitLab Duo CLI displays an error that explains why.

Users can enable a blocked plugin or disable a required plugin, but the change has no effect.
Blocked plugins never load, and required plugins always load.

If the GitLab Duo CLI cannot read the managed settings file, or allowedMarketplaces or
blockedMarketplaces is not valid, the GitLab Duo CLI blocks all marketplaces.
If an entry in enabledPlugins is not valid, the GitLab Duo CLI blocks that plugin.

## Create a marketplace

To create a marketplace, add a marketplace.json file at the root of a Git repository or a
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

Each entry in plugins must set source to a path relative to the marketplace root, starting with
./.
