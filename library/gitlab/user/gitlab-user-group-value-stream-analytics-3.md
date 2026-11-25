---
title: "Value stream analytics: Stage measurement (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/value_stream_analytics
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Value stream analytics: Stage measurement (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics.md
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics-2.md
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics-4.md
---

# Value stream analytics

> Source: https://docs.gitlab.com/user/group/value_stream_analytics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Value stream analytics: Stage measurement (cont. 1).

## Stage measurement (cont. 1)

| Stage   | Measurement method   |
| ------- | -------------------- |
| Issue     | The median time between creating an issue and taking action to solve it, by either labeling it or adding it to a milestone, whichever comes first. The label is tracked only if it already has an [issue board list](https://docs.gitlab.com/project/issue_board.md) created for it. |
| Plan      | The median time between the action you took for the previous stage, and pushing the first commit to the branch. The first commit on the branch triggers the separation between Plan and Code. At least one of the commits in the branch must contain the related issue number (for example, #42). If none of the commits in the branch mention the related issue number, it is not considered in the measurement time of the stage. |
| Code      | The median time between pushing a first commit (previous stage) and creating a merge request (MR) related to that commit. The key to keep the process tracked is to include the [issue closing pattern](https://docs.gitlab.com/project/issues/managing_issues.md#default-closing-pattern) in the description of the merge request. For example, Closes #xxx, where xxx is the number of the issue related to this merge request. If the closing pattern is not present, then the calculation uses the creation time of the first commit in the merge request as the start time. |
| Test      | The median time to run the entire pipeline for that project. It's related to the time GitLab CI/CD takes to run every job for the commits pushed to that merge request. It is basically the start->finish time for all pipelines. |
| Review    | The median time taken to review a merge request that has a closing issue pattern, between its creation and until it's merged. |
| Staging   | The median time between merging a merge request that has a closing issue pattern until the very first deployment to a production environment. If there isn't a production environment, this is not tracked. |

## Stage measurement (cont. 2)

> [!note]
> Value stream analytics works on timestamp data and aggregates only the final start and stop events of the stage. For items that move back and forth between stages multiple times, the stage time is calculated solely from the final events' timestamps.

## Production environment

Value stream analytics treats an environment as a production environment when its
[deployment tier](by-subject/gitlab/ci/gitlab-ci-environments.md) is production.
GitLab infers the tier from the environment name, unless you set it with the
[deployment_tier keyword](by-subject/gitlab/ci/gitlab-ci-yaml.md).

When a production deployment runs from a tag, GitLab sets
Merge request first deployed to production on merge requests that:

- Are merged and have commits in the tag that were not part of the environment's previous deployment.
- Do not already have this event.

If the environment has no previous deployment, GitLab uses all merged merge requests that
target the default branch, but only when the default branch contains the tag's commit.
Otherwise, no merge request gets the event.
