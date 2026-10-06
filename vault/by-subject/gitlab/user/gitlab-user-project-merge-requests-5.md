---
title: "Merge requests: Update merge requests when target branch merges"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/merge_requests
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Merge requests: Update merge requests when target branch merges."
relates_to: ["gitlab-user-project-merge-requests", "gitlab-user-project-merge-requests-4", "gitlab-user-project-merge-requests-6"]
---

# Merge requests

> Source: https://docs.gitlab.com/user/project/merge_requests · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Merge requests: Update merge requests when target branch merges.

## Update merge requests when target branch merges

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Merge requests are often chained together, with one merge request that depends on
the code added or changed in another merge request. To support small, individual
merge requests, GitLab can update up to four open merge requests when their
target branch merges into `main`. For example:

- Merge request 1: merge `feature-alpha` into `main`.
- Merge request 2: merge `feature-beta` into `feature-alpha`.

If these merge requests are open at the same time, and merge request 1 (`feature-alpha`)
merges into `main`, GitLab updates the destination of merge request 2 from `feature-alpha`
to `main`.

Merge requests with interconnected content updates are usually handled in one of these ways:

- Merge request 1 merges into `main` first. Merge request 2 is then
  retargeted to `main`.
- Merge request 2 merges into `feature-alpha`. The updated merge request 1, which
  now contains the contents of `feature-alpha` and `feature-beta`, merges into `main`.

This feature works only when a merge request is merged. Selecting **Remove source branch**
after merging does not retarget open merge requests. This improvement is
[proposed as a follow-up](https://gitlab.com/gitlab-org/gitlab/-/issues/321559).

## Merge request workflows

For a software developer who works in a team:

1. You check out a new branch, and submit your changes through a merge request.
1. You gather feedback from your team.
1. You optimize your code with [code quality reports](../../../ci/testing/code_quality.md).
1. You verify your changes with [unit test reports](../../../ci/testing/unit_test_reports.md) in GitLab CI/CD.
1. You avoid dependencies with licenses that are not compatible with your project, with
   [license approval policies](../../compliance/license_approval_policies.md).
1. You request the [approval](approvals/_index.md) from your manager.
1. Your manager:
   1. Pushes a commit with their final review.
   1. Approves the merge request.
   1. Sets it to [auto-merge](auto_merge.md) (formerly **Merge when pipeline succeeds**).
1. Your changes get deployed to production with
   [manual jobs](../../../ci/jobs/job_control.md#create-a-job-that-must-be-run-manually) for GitLab CI/CD.
1. Your implementation ships to your customer.

For a web developer who writes a webpage for your company's website:

1. You check out a new branch and submit a new page through a merge request.
1. You gather feedback from your reviewers.
1. You preview your changes with [review apps](../../../ci/review_apps/_index.md).
1. You ask your web designers to implement their changes.
1. You request the approval from your manager.
1. After approval, GitLab:
   - [Squashes](squash_and_merge.md) the commits.
   - Merges the commit.
   - [Deploys the changes to staging with GitLab Pages](https://about.gitlab.com/blog/ci-deployment-and-environments/).
1. Your production team cherry-picks the merge commit into production.

## Filter activity in a merge request

To understand the history of a merge request, filter its activity feed to show you
only the items that are relevant to you.

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Code** > **Merge requests**.
1. Select a merge request.
1. Scroll to **Activity**.
1. On the right side of the page, select **Activity filter** to show the filter options.
   If you've already selected filter options, this field shows a summary of your
   choices, like **Activity + 5 more**.
1. Select the types of activity you want to see. Options include:

   - Assignees & Reviewers
   - Approvals
   - Comments (from bots)
   - Comments (from users)
   - Commits & branches
   - Edits
   - Labels
   - Lock status
   - Mentions
   - Merge request status
   - Tracking

1. Optional. Select **Sort** ({{< icon name="sort-lowest" >}}) to reverse the sort order.

Your selection persists across all merge requests. You can also change the
sort order with the sort button on the right.
