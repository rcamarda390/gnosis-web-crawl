---
title: "CI/CD pipelines: Pipeline security on protected branches"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD pipelines: Pipeline security on protected branches."
relates_to: ["gitlab-ci-pipelines", "gitlab-ci-pipelines-5", "gitlab-ci-pipelines-7"]
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD pipelines: Pipeline security on protected branches.

## Pipeline security on protected branches

A strict security model is enforced when pipelines are executed on
[protected branches](../../user/project/repository/branches/protected.md).

The following actions are allowed on protected branches if the user is
[allowed to merge or push](../../user/project/repository/branches/protected.md)
to that specific branch:

- Run manual pipelines (using the [Web UI](#run-a-pipeline-manually) or [pipelines API](#pipelines-api)).
- Run scheduled pipelines.
- Run pipelines using trigger tokens.
- Run on-demand DAST scan.
- Run manual jobs on existing pipelines.
- Retry or cancel existing jobs (using the Web UI or pipelines API).

**Variables** marked as **protected** are accessible to jobs that run in pipelines for protected branches. Only assign users the right to merge to protected branches if they have permission to access sensitive information like deployment credentials and tokens.

**Runners** marked as **protected** can run jobs only on protected
branches, preventing untrusted code from executing on the protected runner and
preserving deployment keys and other credentials from being unintentionally
accessed. To ensure that jobs intended to be executed on protected
runners do not use regular runners, they must be [tagged](../yaml/_index.md#tags) accordingly.

Review how access to protected variables and runners work in the
[context of Merge request pipelines](merge_request_pipelines.md#control-access-to-protected-variables-and-runners).

Review the [deployment safety](../environments/deployment_safety.md)
page for additional security recommendations for securing your pipelines.

## Trigger a pipeline when an upstream project is rebuilt

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

You can set up your project to automatically trigger a pipeline based on tags in a different project.
When a new tag pipeline in the subscribed project finishes, it triggers a pipeline on your project's default branch,
regardless of the tag pipeline's success, failure, or cancellation.

As an alternative, you can use [CI/CD jobs with pipeline trigger tokens](../triggers/_index.md#use-a-cicd-job)
to trigger pipelines when another pipeline runs. This method is more reliable and flexible
than pipeline subscriptions and is the recommended approach.

Prerequisites:

- The upstream project must be [public](../../user/public_access.md).
- The user must have the Developer role in the upstream project.

To trigger the pipeline when the upstream project is rebuilt:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **CI/CD**.
1. Expand **Pipeline subscriptions**.
1. Select **Add project**.
1. Enter the project you want to subscribe to, in the format `<namespace>/<project>`.
   For example, if the project is `https://gitlab.com/gitlab-org/gitlab`, use `gitlab-org/gitlab`.
1. Select **Subscribe**.

The maximum number of upstream pipeline subscriptions is 2 by default, for both the upstream and
downstream projects. On GitLab Self-Managed, an administrator can change this
[limit](../../administration/cicd/limits.md#number-of-cicd-subscriptions-to-a-project).
