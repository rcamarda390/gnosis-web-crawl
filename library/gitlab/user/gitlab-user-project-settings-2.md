---
title: "Project settings: Turn off project email notifications"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/settings
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Project settings: Turn off project email notifications."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-settings.md
  - by-subject/gitlab/user/gitlab-user-project-settings-3.md
---

# Project settings

> Source: https://docs.gitlab.com/user/project/settings · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Project settings: Turn off project email notifications.

## Turn off project email notifications

Prerequisites:

- You must have the Owner role for the project.

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > General.
1. Expand the Visibility, project features, permissions section.
1. Clear the Enable email notifications checkbox.

### Turn off diff previews in project email notifications

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/24733) in GitLab 15.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named diff_preview_in_email. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/382055) in GitLab 17.1. Feature flag diff_preview_in_email removed.

When you review code in a merge request and comment on a line of code, GitLab
includes a few lines of the diff in the email notification to participants.
Some organizational policies treat email as a less secure system, or might not
control their own infrastructure for email. This can present risks to IP or
access control of source code.

Prerequisites:

- You must have the Owner role for the project.

To turn off diff previews for a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > General.
1. Expand the Visibility, project features, permissions section.
1. Clear Include diff previews.
1. Select Save changes.

## Configure merge request settings for a project

Configure your project's merge request settings:

- Set up the [merge request method](https://docs.gitlab.com/user/merge_requests/methods/_index.md) (merge commit, fast-forward merge).
- Add merge request [description templates](by-subject/gitlab/user/gitlab-user-project-description-templates.md).
- Turn on:
  - [Merge request approvals](https://docs.gitlab.com/user/merge_requests/approvals/_index.md).
  - [Status checks](https://docs.gitlab.com/user/merge_requests/status_checks.md).
  - [Merge only if pipeline succeeds](https://docs.gitlab.com/user/merge_requests/auto_merge.md).
  - [Merge only when all threads are resolved](by-subject/gitlab/user/gitlab-user-project-merge-requests.md).
  - [Required associated issue from Jira](https://docs.gitlab.com/integration/jira/issues.md#require-associated-jira-issue-for-merge-requests-to-be-merged).
  - [Merge request title validation](https://docs.gitlab.com/user/merge_requests/title_validation.md).
  - [Automatic rebase before merge](https://docs.gitlab.com/user/merge_requests/methods/_index.md#automatic-rebase-before-merge) for semi-linear and fast-forward merge methods.
  - Delete source branch when merge request is accepted option by default.
- Configure:
  - [Suggested changes commit messages](https://docs.gitlab.com/user/merge_requests/reviews/suggestions.md#configure-the-commit-message-for-applied-suggestions).
  - [Merge and squash commit message templates](https://docs.gitlab.com/user/merge_requests/commit_templates.md).
  - [Merge request title templates](https://docs.gitlab.com/user/merge_requests/title_templates.md).
  - [Default target project](https://docs.gitlab.com/user/merge_requests/creating_merge_requests.md#set-the-default-target-project) for merge requests coming from forks.

## Delete the source branch on merge by default

- Instance default [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/465720) in GitLab 19.6.

In merge requests, you can change the default behavior so that the
Delete the source branch checkbox is always selected.

To set this default:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > Merge requests.
1. Select Enable "Delete source branch" option by default.
1. Select Save changes.

This setting applies to merge requests with a source branch in this project.
For merge requests from a fork, the default comes from the fork's setting, not this project's.
New forks use the instance default instead of inheriting this setting from the source project.

On GitLab Self-Managed and GitLab Dedicated, administrators can set the default for new projects.
Changing this default does not affect existing projects.

Prerequisites:

- Administrator access.

To set the default for new projects:

1. In the upper-right corner, select Admin.
1. Select Settings > General.
1. Expand Merge requests.
1. Select or clear Enable "Delete source branch" option by default.
1. Select Save changes.
