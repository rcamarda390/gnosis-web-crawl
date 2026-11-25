---
title: "CI/CD pipelines: Pipeline security on protected branches"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD pipelines: Pipeline security on protected branches."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-pipelines.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-5.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-7.md
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD pipelines: Pipeline security on protected branches.

## Pipeline security on protected branches

A strict security model is enforced when pipelines are executed on
[protected branches](https://docs.gitlab.com/user/project/repository/branches/protected.md).

The following actions are allowed on protected branches if the user is
[allowed to merge or push](https://docs.gitlab.com/user/project/repository/branches/protected.md)
to that specific branch:

- Run manual pipelines (using the Web UI or pipelines API).
- Run scheduled pipelines.
- Run pipelines using trigger tokens.
- Run on-demand DAST scan.
- Run manual jobs on existing pipelines.
- Retry or cancel existing jobs (using the Web UI or pipelines API).

Variables marked as protected are accessible to jobs that run in pipelines for protected branches. Only assign users the right to merge to protected branches if they have permission to access sensitive information like deployment credentials and tokens.

Runners marked as protected can run jobs only on protected
branches, preventing untrusted code from executing on the protected runner and
preserving deployment keys and other credentials from being unintentionally
accessed. To ensure that jobs intended to be executed on protected
runners do not use regular runners, they must be [tagged](by-subject/gitlab/ci/gitlab-ci-yaml.md) accordingly.

Review how access to protected variables and runners work in the
[context of Merge request pipelines](https://docs.gitlab.com/ci/merge_request_pipelines.md#control-access-to-protected-variables-and-runners).

Review the [deployment safety](https://docs.gitlab.com/environments/deployment_safety.md)
page for additional security recommendations for securing your pipelines.

## Trigger a pipeline when an upstream project is rebuilt

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

You can set up your project to automatically trigger a pipeline based on tags in a different project.
When a new tag pipeline in the subscribed project finishes, it triggers a pipeline on your project's default branch,
regardless of the tag pipeline's success, failure, or cancellation.

As an alternative, you can use [CI/CD jobs with pipeline trigger tokens](https://docs.gitlab.com/triggers/_index.md#use-a-cicd-job)
to trigger pipelines when another pipeline runs. This method is more reliable and flexible
than pipeline subscriptions and is the recommended approach.

Prerequisites:

- The upstream project must be [public](by-subject/gitlab/user/gitlab-user-public-access.md).
- The user must have the Developer role in the upstream project.

To trigger the pipeline when the upstream project is rebuilt:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. Select.
1. Enter the project you want to subscribe to, in the format <namespace>/<project>.
   For example, if the project is https://gitlab.com/gitlab-org/gitlab, use gitlab-org/gitlab.
1. Select.

The maximum number of upstream pipeline subscriptions is 2 by default, for both the upstream and
downstream projects. On GitLab Self-Managed, an administrator can change this
[limit](https://docs.gitlab.com/administration/cicd/limits.md#number-of-cicd-subscriptions-to-a-project).

## How pipeline duration is calculated

The total running time for a given pipeline excludes:

- The duration of the initial run for any job that is retried or manually re-run.
- Any pending (queue) time.

That means that if a job is retried or manually re-run, only the duration of the latest run is included in the total running time.

Each job is represented as a Period, which consists of:

- Period#first (when the job started).
- Period#last (when the job finished).

For example:

- A (0, 2)
- A' (2, 4)
  - A' retries A
- B (1, 3)
- C (6, 7)

In the example:

- A begins at 0 and ends at 2.
- A' begins at 2 and ends at 4.
- B begins at 1 and ends at 3.
- C begins at 6 and ends at 7.

Visually, it can be viewed as:

```plaintext
0  1  2  3  4  5  6  7
AAAAAAA
   BBBBBBB
      A'A'A'A
                  CCCC
```

Because A is retried, it is ignored, and only job A' is counted.
The union of B, A', and C is (1, 4) and (6, 7). Therefore, the total
running time is:

```plaintext
(4 - 1) + (7 - 6) => 4
```
