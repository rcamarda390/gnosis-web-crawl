---
title: "GitLab Duo CLI settings: File format"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/settings
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo CLI settings: File format."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-settings-2.md
---

# GitLab Duo CLI settings

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/settings · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo CLI settings: File format.

## File format

The file must contain a JSON object, and can include comments (// and /* */) and trailing commas.

The following example sets every setting you can enforce:

```json
{
  "telemetry": {
    "enabled": false
  },
  "showWorkItemsInNewSessions": true,
  "goalFlowInWelcomePrompts": true,
  "notifications": {
    "channel": "auto" // or "disabled"
  },
  "plugins": {
    "allowedMarketplaces": [
      { "source": "hostPattern", "hostPattern": "^gitlab\\.example\\.com$" }
    ],
    "blockedMarketplaces": [],
    "additionalMarketplaces": {},
    "enabledPlugins": {},
    "trustMessage": "Install only plugins your security team has approved."
  },
}
```

For information about the plugins settings, see
[control plugins for your organization](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize.md).

## Settings precedence

For each setting, the GitLab Duo CLI uses the first value it finds, in this order:

1. The managed settings file, if your organization enforces the setting.
1. Command-line options and environment variables, which apply to the current session only.
1. The settings file.
1. The default value.

Some settings restrict what users can do, for example which plugin marketplaces they can use.
For these settings, the GitLab Duo CLI combines the values from every file and applies all of the restrictions.
Users can add restrictions, but can't remove restrictions set in the managed settings file.
