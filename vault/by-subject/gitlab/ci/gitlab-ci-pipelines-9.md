---
title: "CI/CD pipelines: Troubleshooting"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD pipelines: Troubleshooting."
relates_to: ["gitlab-ci-pipelines", "gitlab-ci-pipelines-8"]
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD pipelines: Troubleshooting.

## Troubleshooting

### Pipeline subscriptions continue after user deletion

When a user [deletes their GitLab.com account](../../user/profile/account/delete_account.md#delete-your-own-account),
the deletion does not occur for seven days. During this period, any pipeline subscriptions created by that user
continue to run with the user's original permissions. To prevent unauthorized pipeline executions,
immediately update pipeline subscription settings for the deleted user.

### Pre-filled variables do not show up in **New Pipeline** page

If the predefined variables for a pipeline are [defined in a separate file](../yaml/includes.md),
they might not display in the **New Pipeline** page. You must have permission to
access the separate file, or else the predefined variables cannot be displayed.
