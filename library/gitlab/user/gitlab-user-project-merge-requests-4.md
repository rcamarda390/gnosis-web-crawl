---
title: "Merge requests: Delete the source branch"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/merge_requests
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Merge requests: Delete the source branch."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-merge-requests.md
  - by-subject/gitlab/user/gitlab-user-project-merge-requests-3.md
  - by-subject/gitlab/user/gitlab-user-project-merge-requests-5.md
---

# Merge requests

> Source: https://docs.gitlab.com/user/project/merge_requests · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Merge requests: Delete the source branch.

## Delete the source branch

- Option to delete the source branch from a closed merge request [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/237646) in GitLab 19.1.

To delete the source branch for a merge request:

- When you create a merge request, by selecting Delete source branch when merge request accepted.
- When you merge a merge request, if you have the Maintainer role, by selecting Delete source branch.
- When you close a merge request without merging, by selecting Delete source branch.

An administrator can make this option the default in the project's settings.
For merge requests from forks, GitLab reads the Delete source branch default from the fork, not the target project.

The user who sets auto-merge or merges the merge request performs the branch deletion.
If that user lacks the correct role, such as in a forked project, the source branch deletion fails.

## Update merge requests when target branch merges

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Merge requests are often chained together, with one merge request that depends on
the code added or changed in another merge request.

To support small, individual merge requests, GitLab can update up to four open merge requests
that target the same branch. When you merge that branch and delete it, GitLab retargets them
to the branch you merged into. For example:

- Merge request 1: merge feature-alpha into main.
- Merge request 2: merge feature-beta into feature-alpha.

If these merge requests are open at the same time, and merge request 1 (feature-alpha)
merges into main and you delete feature-alpha, GitLab updates the destination of
merge request 2 from feature-alpha to main.

Merge requests with interconnected content updates are usually handled in one of these ways:

- Merge request 1 merges into main first. Merge request 2 is then
  retargeted to main.
- Merge request 2 merges into feature-alpha. The updated merge request 1, which
  now contains the contents of feature-alpha and feature-beta, merges into main.

GitLab retargets open merge requests only if you delete the source branch as part of the merge.
If you delete the source branch after the merge, GitLab does not retarget open merge requests.
This improvement is proposed in [issue 321559](https://gitlab.com/gitlab-org/gitlab/-/issues/321559).

## Merge request workflows

For a software developer who works in a team:

1. You check out a new branch, and submit your changes through a merge request.
1. You gather feedback from your team.
1. You optimize your code with [code quality reports](https://docs.gitlab.com/ci/testing/code_quality.md).
1. You verify your changes with [unit test reports](https://docs.gitlab.com/ci/testing/unit_test_reports.md) in GitLab CI/CD.
1. You avoid dependencies with licenses that are not compatible with your project, with
   [license approval policies](https://docs.gitlab.com/compliance/license_approval_policies.md).
1. You request the [approval](https://docs.gitlab.com/user/project/approvals/_index.md) from your manager.
1. Your manager:
   1. Pushes a commit with their final review.
   1. Approves the merge request.
   1. Sets it to [auto-merge](https://docs.gitlab.com/user/project/auto_merge.md) (formerly Merge when pipeline succeeds).
1. Your changes get deployed to production with
   [manual jobs](https://docs.gitlab.com/ci/jobs/job_control.md#create-a-job-that-must-be-run-manually) for GitLab CI/CD.
1. Your implementation ships to your customer.

For a web developer who writes a webpage for your company's website:

1. You check out a new branch and submit a new page through a merge request.
1. You gather feedback from your reviewers.
1. You preview your changes with [review apps](https://docs.gitlab.com/ci/review_apps/_index.md).
1. You ask your web designers to implement their changes.
1. You request the approval from your manager.
1. After approval, GitLab:
   - [Squashes](https://docs.gitlab.com/user/project/squash_and_merge.md) the commits.
   - Merges the commit.
   - [Deploys the changes to staging with GitLab Pages](https://about.gitlab.com/blog/ci-deployment-and-environments/).
1. Your production team cherry-picks the merge commit into production.
