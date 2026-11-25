---
title: "Merge requests"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/merge_requests
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Merge requests."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-merge-requests-2.md
---

# Merge requests

> Source: https://docs.gitlab.com/user/project/merge_requests · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Merge requests.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Merge requests provide a central location for your team to review code, have discussions,
and track code changes.
To help describe why a change was made, link a merge request to an issue and
automatically close the issue when the merge request merges.

Merge requests help ensure subject matter experts review your proposed changes and
your organization's security requirements are met.
When you create your merge request early in the development process, your team has time to catch bugs and code quality problems.

When viewing a merge request, you see:

- A description of the request.
- Code changes and inline code reviews.
- Information about CI/CD pipelines.
- Mergeability reports.
- Comments.
- The list of commits.

## Assignees and reviewers

A merge request has two roles:

- Assignee: Owns the merge request and is responsible for its progress.
  The assignee is usually the author.
- Reviewer: Reviews the changes and provides feedback.
  A reviewer can request changes or, if eligible, approve the merge request.

Your project's [approval rules and settings](https://docs.gitlab.com/user/project/approvals/_index.md) determine who can approve
merge requests.

For more information, see assign an assignee and
[request a reviewer](https://docs.gitlab.com/user/project/reviews/_index.md#request-a-review).

## Create a merge request

Learn the different ways to [create a merge request](https://docs.gitlab.com/user/project/creating_merge_requests.md).

### Use merge request templates

When you create a merge request, GitLab checks for the existence of a
[description template](by-subject/gitlab/user/gitlab-user-project-description-templates.md) to add data to your merge request.
GitLab checks these locations in order from 1 to 5, and applies the first template
found to your merge request:

| Name | Project UI<br>setting | Group<br>default.md | Instance<br>default.md | Project<br>default.md | No template |
|:-----|:---------------------:|:---------------------:|:------------------------:|:-----------------------:|:-----------:|
| Standard commit message | 1  |           2           |            3             |            4            |      5      |
| Commit message with an issue closing pattern like Closes #1234 | 1 | 2 | 3 | 4 | 5 \* |
| Branch name [prefixed with an issue ID](https://docs.gitlab.com/user/repository/branches/_index.md#prefix-branch-names-with-a-number), like 1234-example | 1 \* | 2 \* | 3 \* | 4 \* | 5 \* |

> [!note]
> Items marked with an asterisk (\*) also append an [issue closing pattern](https://docs.gitlab.com/user/issues/managing_issues.md#closing-issues-automatically).
