---
title: "Project settings: Add additional webhook triggers for project access token expiration"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/settings
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Project settings: Add additional webhook triggers for project access token expiration."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-settings.md
  - by-subject/gitlab/user/gitlab-user-project-settings-2.md
---

# Project settings

> Source: https://docs.gitlab.com/user/project/settings · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Project settings: Add additional webhook triggers for project access token expiration.

## Add additional webhook triggers for project access token expiration

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/499732) 60- and 30-day triggers to project and group access token webhooks in GitLab 17.9 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named extended_expiry_webhook_execution_setting. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/513684) in GitLab 17.10. Feature flag extended_expiry_webhook_execution_setting removed.

GitLab sends multiple [expiry emails](https://docs.gitlab.com/user/project/project_access_tokens.md#project-access-token-expiry-emails)
and triggers a related [webhook](by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md)
before a project token expires. By default, these webhooks trigger 7 days before a token expires.

To configure these webhooks to also trigger 60 days and 30 days before a token expires:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > General.
1. Expand the Visibility, project features, permissions section.
1. Select the Add additional webhook triggers for project access token expiration checkbox.
1. Select Save changes.

## Turn off CI/CD for a project

If your project doesn't use CI/CD, you can turn it off.
This removes the CI/CD banner from merge requests.

To turn off CI/CD:

1. In the left sidebar, select Search or go to and find your project.
1. Select Settings > General.
1. Expand Visibility, project features, permissions.
1. Turn off the CI/CD toggle.
1. Select Save changes.
