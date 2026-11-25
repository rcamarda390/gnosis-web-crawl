---
title: "CI/CD inputs: For a pipeline"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD inputs: For a pipeline."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-inputs.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-6.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-8.md
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD inputs: For a pipeline.

## For a pipeline

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/16321) in GitLab 17.11.

Inputs provide advantages over variables including type checking, validation, and a clear contract.
Unexpected inputs are rejected.
Inputs for pipelines must be defined in the spec:inputs header
of the main .gitlab-ci.yml file. You cannot use inputs defined in included files for pipeline-level configuration.

> [!note]
> In [GitLab 17.7](https://docs.gitlab.com/update/deprecations.md#increased-default-security-for-use-of-pipeline-variables)
> and later, pipeline inputs are recommended over passing [pipeline variables](by-subject/gitlab/ci/gitlab-ci-variables.md).
> For enhanced security, you should [disable pipeline variables](by-subject/gitlab/ci/gitlab-ci-variables.md) when using inputs.

You should always set default values when defining inputs for pipelines.
If any input is missing a default, the pipeline fails when it triggers automatically.
For example, merge request pipelines can trigger for changes to a merge request's source branch.
You cannot manually set inputs for merge request pipelines, so if any input is missing a default,
the pipeline fails. This can also happen for branch pipelines, tag pipelines,
and other automatically triggered pipelines.

You can set input values with:

- [Downstream pipelines](https://docs.gitlab.com/pipelines/downstream_pipelines.md#pass-inputs-to-a-downstream-pipeline)
- [Manually run pipelines](by-subject/gitlab/ci/gitlab-ci-pipelines.md).
- The [pipeline triggers API](https://docs.gitlab.com/api/pipeline_triggers.md#trigger-a-pipeline-with-a-token)
- The [pipelines API](https://docs.gitlab.com/api/pipelines.md#create-a-new-pipeline)
- Git [push options](https://docs.gitlab.com/topics/git/commit.md#push-options-for-gitlab-cicd)
- [Pipeline schedules](https://docs.gitlab.com/pipelines/schedules.md#create-a-pipeline-schedule)
- The [trigger keyword](https://docs.gitlab.com/pipelines/downstream_pipelines.md#pass-inputs-to-a-downstream-pipeline)

A pipeline can take up to 20 inputs.

## For a pipeline (cont. 1)

Feedback is welcome on [this issue](https://gitlab.com/gitlab-org/gitlab/-/issues/533802).

You can pass inputs to [downstream pipelines](https://docs.gitlab.com/pipelines/downstream_pipelines.md),
if the downstream pipeline's configuration file uses spec:inputs.

For example, with [trigger:inputs](by-subject/gitlab/ci/gitlab-ci-yaml.md):

Parent-child pipeline:

```yaml
trigger-job:
  trigger:
    strategy: mirror
    include:
      - local: path/to/child-pipeline.yml
        inputs:
          job-name: "defined"
  rules:
    - if: $CI_PIPELINE_SOURCE == 'merge_request_event'
```

Multi-project pipeline:

```yaml
trigger-job:
  trigger:
    strategy: mirror
    project: project-group/my-downstream-project
    inputs:
      job-name: "defined"
  rules:
    - if: $CI_PIPELINE_SOURCE == 'merge_request_event'
```

> [!note]
> Do not use a [!reference tag](https://docs.gitlab.com/yaml/yaml_optimization.md#reference-tags) as an input
> value or in an input default:, because tags are resolved after inputs are interpolated.

#### Define pipeline inputs in external files

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/206931) in GitLab 18.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_file_inputs. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/579240) in GitLab 18.9. Feature flag ci_file_inputs removed.

To reuse pipeline input definitions across multiple CI/CD configurations, define them in external files,
then include them in a project's pipeline configuration with [spec:include](by-subject/gitlab/ci/gitlab-ci-yaml.md).

Create a file with input definitions, for example in a file named shared-inputs.yml:

```yaml
inputs:
  environment:
    description: "Deployment environment"
    options: ['staging', 'production']
  region:
    default: 'us-east-1'
```

Then you can include the external inputs in your .gitlab-ci.yml with local:
