---
title: "CI/CD pipelines: Skip a pipeline"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD pipelines: Skip a pipeline."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-pipelines.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-4.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-6.md
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD pipelines: Skip a pipeline.

## Skip a pipeline

You can skip a pipeline when you don't want to run CI/CD for a push or a merge request.

When you skip a pipeline:

- An empty pipeline, with no jobs or stages, is still created in GitLab.
  The pipeline appears in the UI and can be returned in API responses.
- The pipeline status is Skipped in the UI, and skipped in the API.

> [!note]
> Pipeline execution policies and scan execution policies can restrict or disable the [skip ci]
> directive. For more information, see:
>
> - The [skip_ci type](https://docs.gitlab.com/user/application_security/policies/pipeline_execution_policies.md#skip_ci-type)
>   in pipeline execution policies.
> - The [skip_ci type](https://docs.gitlab.com/user/application_security/policies/scan_execution_policies.md#skip_ci-type)
>   in scan execution policies.

#### For a push

To push a commit without triggering a pipeline, add [ci skip] or [skip ci], using any
capitalization, to your commit message.

Alternatively, with Git 2.10 or later, use the ci.skip
[Git push option](https://docs.gitlab.com/topics/git/commit.md#push-options-for-gitlab-cicd).

> [!note]
> The ci.skip push option does not skip merge request pipelines.

#### For merge requests

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/256546) in GitLab 19.5
  [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_skip_pipeline_from_mr_title. Enabled by default.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

To skip merge request pipelines, add [ci skip] or [skip ci], using any capitalization, to the
merge request title. This skips basic merge request pipelines, merged results pipelines, and merge
train pipelines. The directive also applies when the merge request has conflicts.

If you add the directive while a merge request is on a merge train, GitLab removes the merge
request from the train because the skipped pipeline is not successful.

## Skip a pipeline (cont. 1)

Merge request pipelines remain skipped until you remove the directive from the title. To then run a
pipeline, on the tab of the merge request, select.

For merged results pipelines, GitLab checks only the title. A directive that a
[merge commit template](https://docs.gitlab.com/user/project/merge_requests/commit_templates.md) adds to the commit
message does not skip the pipeline.

## Delete a pipeline

Prerequisites:

- You must have the Owner role for the project, or administrator access to the instance.
- If [Admin Mode](https://docs.gitlab.com/administration/settings/sign_in_restrictions.md#admin-mode) is enabled for
  the instance, administrators must turn on Admin Mode for their session.

To delete a pipeline:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Select either the pipeline ID (for example #123456789) or the pipeline status icon
   (for example Passed) of the pipeline to delete.
1. In the upper right of the pipeline details page, select .

Deleting a pipeline does not automatically delete its [child pipelines](https://docs.gitlab.com/ci/downstream_pipelines.md#parent-child-pipelines).
See [issue 39503](https://gitlab.com/gitlab-org/gitlab/-/issues/39503) for more details.

> [!warning]
> Deleting a pipeline expires all pipeline caches, and deletes all immediately
> related objects, such as jobs, logs, artifacts, and triggers.
> This action cannot be undone.
