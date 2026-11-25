---
title: "CI/CD pipelines: Pipelines API"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD pipelines: Pipelines API."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-pipelines.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-7.md
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD pipelines: Pipelines API.

## Pipelines API

GitLab provides API endpoints to:

- Perform basic functions. For more information, see [Pipelines API](https://docs.gitlab.com/api/pipelines.md).
- Maintain pipeline schedules. For more information, see [Pipeline schedules API](https://docs.gitlab.com/api/pipeline_schedules.md).
- Trigger pipeline runs. For more information, see:
  - [Triggering pipelines through the API](https://docs.gitlab.com/triggers/_index.md).
  - [Pipeline trigger tokens API](https://docs.gitlab.com/api/pipeline_triggers.md).

## Troubleshooting

### Pipeline subscriptions continue after user deletion

When a user [deletes their GitLab.com account](by-subject/gitlab/user/gitlab-user-profile-account-delete-account.md),
the deletion does not occur for seven days. During this period, any pipeline subscriptions created by that user
continue to run with the user's original permissions. To prevent unauthorized pipeline executions,
immediately update pipeline subscription settings for the deleted user.

### Pre-filled variables do not show up in the New pipeline page

If the predefined variables for a pipeline are [defined in a separate file](https://docs.gitlab.com/yaml/includes.md),
they might not display in the page. You must have permission to
access the separate file, or else the predefined variables cannot be displayed.
