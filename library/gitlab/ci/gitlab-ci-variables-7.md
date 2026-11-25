---
title: "CI/CD variables: Use pipeline variables"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/variables
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD variables: Use pipeline variables."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-variables.md
  - by-subject/gitlab/ci/gitlab-ci-variables-6.md
  - by-subject/gitlab/ci/gitlab-ci-variables-8.md
---

# CI/CD variables

> Source: https://docs.gitlab.com/ci/variables · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD variables: Use pipeline variables.

## Use pipeline variables

- Pipeline variable size limit [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/261789) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_enforce_pipeline_variables_total_size_limit. Enabled by default.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

Pipeline variables are variables that are specified when running a new pipeline.

> [!note]
> In [GitLab 17.7](https://docs.gitlab.com/update/deprecations.md#increased-default-security-for-use-of-pipeline-variables)
> and later, [pipeline inputs](by-subject/gitlab/ci/gitlab-ci-inputs.md) are recommended over passing pipeline variables.
> For enhanced security, you should disable pipeline variables when using inputs.

Prerequisites:

- You must have the Developer role in the project.

You can specify a pipeline variable when you:

- [Run a pipeline manually](https://docs.gitlab.com/jobs/job_control.md#specify-variables-when-running-manual-jobs) in the UI.
- Create a [scheduled pipeline](https://docs.gitlab.com/pipelines/schedules.md#create-a-pipeline-schedule).
- Create a pipeline by using [the pipelines API endpoint](https://docs.gitlab.com/api/pipelines.md#create-a-new-pipeline).
- Create a pipeline by using [the triggers API endpoint](https://docs.gitlab.com/triggers/_index.md#pass-cicd-variables-in-the-api-call).
- Use [push options](https://docs.gitlab.com/topics/git/commit.md#push-options-for-gitlab-cicd).
- Pass variables to a downstream pipeline by using either the [variables keyword](https://docs.gitlab.com/pipelines/downstream_pipelines.md#pass-cicd-variables-to-a-downstream-pipeline),
  [trigger:forward keyword](by-subject/gitlab/ci/gitlab-ci-yaml.md) or [dotenv variables](https://docs.gitlab.com/pipelines/downstream_pipelines.md#pass-dotenv-variables-created-in-a-job).

These variables have high precedence and can override variables with the same name defined in the
project, group, or instance settings, or in the .gitlab-ci.yml file.

## Use pipeline variables (cont. 1)

> [!warning]
> You should avoid overriding predefined variables in most cases, as it can cause the pipeline to behave unexpectedly.

The total size of all pipeline variables in a pipeline, including keys and values, is limited to 10 MiB.
If the pipeline variables exceed this limit, the pipeline is not created and fails with the error
Failed to build pipeline variables: total size exceeds the limit of 10 MiB.

## Pipeline variable limits

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/253433) in GitLab 19.6.

Pipeline variables have a [count limit](https://docs.gitlab.com/administration/cicd/limits.md#limit-pipeline-variables),
and values are bound by the [shared size limits](https://docs.gitlab.com/administration/cicd/limits.md#limit-cicd-variable-values).
Variables defined in the .gitlab-ci.yml file are not checked, except when a trigger job passes them to a
[downstream pipeline](https://docs.gitlab.com/pipelines/downstream_pipelines.md#pass-cicd-variables-to-a-downstream-pipeline).
All variables that a trigger job passes downstream count as pipeline variables of the downstream pipeline.
For pipelines created with the trigger API, the [TRIGGER_PAYLOAD](https://docs.gitlab.com/triggers/_index.md#access-webhook-payload)
variable also counts toward these limits.

| Limit                           | GitLab.com | Default (GitLab Self-Managed and GitLab Dedicated) |
|---------------------------------|------------|----------------------------------------------------|
| Variables per pipeline          | 1200       | Not set                                            |
| Value size                      | 128 KiB    | Not set                                            |
| Value size, file type variables | 1 MiB      | Not set                                            |
