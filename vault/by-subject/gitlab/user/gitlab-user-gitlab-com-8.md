---
title: "GitLab.com settings: Merge request limits"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab.com settings: Merge request limits."
relates_to: ["gitlab-user-gitlab-com", "gitlab-user-gitlab-com-7", "gitlab-user-gitlab-com-9"]
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab.com settings: Merge request limits.

## Merge request limits

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/521970) in GitLab 17.10 [with a feature flag](../../administration/feature_flags/_index.md) named `merge_requests_diffs_limit`. Disabled by default.
- [Enabled on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/issues/521970) in GitLab 17.10.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/537447) in GitLab 19.0. Feature flag `merge_requests_diffs_limit` removed.

{{< /history >}}

GitLab limits each merge request to 1000 [diff versions](../project/merge_requests/versions.md).
Merge requests that reach this limit cannot be updated further. Instead,
close the affected merge request and create a new merge request.

### Diff commits limit

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/527036) in GitLab 17.11 [with a feature flag](../../administration/feature_flags/_index.md) named `merge_requests_diff_commits_limit`. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/537446) in GitLab 19.0. Feature flag `merge_requests_diff_commits_limit` removed.

{{< /history >}}

GitLab limits each merge request to 1,000,000 (one million) diff commits.
Merge requests that reach this limit cannot be updated further. Instead,
close the affected merge request and create a new merge request.

## Password requirements

GitLab.com sets these requirements for passwords on new accounts and password changes:

- Minimum character length 8 characters.
- Maximum character length 128 characters.
- All characters are accepted. For example, `~`, `!`, `@`, `#`, `$`, `%`, `^`, `&`, `*`, `()`,
  `[]`, `_`, `+`, `=`, and `-`.

## Group creation

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/506673) in GitLab 18.0
- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/560840) the GitLab SAAS administrator exception in GitLab 18.5

{{< /history >}}

On GitLab.com, [top-level group creation](../../api/groups.md#create-a-group) is only allowed through the UI. Only administrators can use the API to create top-level groups.

## Project and group deletion

Settings related to the deletion of projects and groups.

### Delayed group deletion

{{< history >}}

- [Moved](https://gitlab.com/groups/gitlab-org/-/work_items/17208) from GitLab Premium to GitLab Free in 18.0.
- [Increased deletion period](https://gitlab.com/groups/gitlab-org/-/work_items/17375) from seven days to 30 days in 18.0.2.

{{< /history >}}

Groups are permanently deleted after a 30-day delay.

See how to [view and restore groups marked for deletion](../group/_index.md#restore-a-group).

### Delayed project deletion

{{< history >}}

- [Moved](https://gitlab.com/groups/gitlab-org/-/work_items/17208) from GitLab Premium to GitLab Free in 18.0.
- [Increased deletion period](https://gitlab.com/groups/gitlab-org/-/work_items/17375) from seven-days to 30 days in 18.0.2.

{{< /history >}}

Projects are permanently deleted after a 30-day delay.

See how to [view and restore projects marked for deletion](../project/working_with_projects.md#restore-a-project).

### Dormant project deletion

[Dormant project deletion](../../administration/dormant_project_deletion.md) is disabled on GitLab.com.
