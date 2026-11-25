---
title: "CI/CD YAML syntax reference: trigger (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: trigger (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-63.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-65.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: trigger (cont. 1).

## trigger (cont. 1)

- You can use when:manual in the same job as trigger, but you cannot
  use the API to start when:manual trigger jobs. See [issue 284086](https://gitlab.com/gitlab-org/gitlab/-/issues/284086)
  for more details.
- You cannot [manually specify CI/CD variables](https://docs.gitlab.com/jobs/job_control.md#specify-variables-when-running-manual-jobs)
  before running a manual trigger job.
- CI/CD variables defined in a top-level variables section (globally) or in the trigger job are forwarded
  to the downstream pipeline as [trigger variables](https://docs.gitlab.com/pipelines/downstream_pipelines.md#pass-cicd-variables-to-a-downstream-pipeline).
- [Pipeline variables](by-subject/gitlab/ci/gitlab-ci-variables.md) are not passed
  to downstream pipelines by default. Use trigger:forward to forward
  these variables to downstream pipelines.
- [Job-only variables](https://docs.gitlab.com/variables/predefined_variables.md#variable-availability)
  are not available in trigger jobs.
- Environment variables [defined in the runner's config.toml](https://docs.gitlab.com/runner/configuration/advanced-configuration/#the-runners-section) are not available to trigger jobs and are not passed to downstream pipelines.
- You cannot use needs:pipeline:job in a trigger job.

Related topics:

- [Multi-project pipeline configuration examples](https://docs.gitlab.com/pipelines/downstream_pipelines.md#trigger-a-downstream-pipeline-from-a-job-in-the-gitlab-ciyml-file).
- To run a pipeline for a specific branch, tag, or commit, you can use a [trigger token](https://docs.gitlab.com/triggers/_index.md)
  to authenticate with the [pipeline triggers API](https://docs.gitlab.com/api/pipeline_triggers.md).
  The trigger token is different than the trigger keyword.

#### trigger:inputs

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/519963) in GitLab 17.11.

Use trigger:inputs to set the [inputs](by-subject/gitlab/ci/gitlab-ci-inputs.md) for a multi-project pipeline
when the downstream pipeline configuration uses spec:inputs.

## trigger (cont. 2)

Example of trigger:inputs:

```yaml
trigger:
  - project: 'my-group/my-project'
    inputs:
      website: "My website"
```

#### trigger:include

Use trigger:include to declare that a job is a "trigger job" which starts a
[child pipeline](https://docs.gitlab.com/pipelines/downstream_pipelines.md#parent-child-pipelines).

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- The path to the child pipeline's configuration file.

Support for CI/CD variables in the path is limited, see
[Variable in a trigger:include path is empty or has an unexpected value](https://docs.gitlab.com/pipelines/downstream_pipelines_troubleshooting.md#variable-in-a-triggerinclude-path-is-empty-or-has-an-unexpected-value). Consider using [inputs](by-subject/gitlab/ci/gitlab-ci-inputs.md) instead.

Example of trigger:include:

```yaml
trigger-child-pipeline:
  trigger:
    include: path/to/child-pipeline.gitlab-ci.yml
```

Additional details:

Use:

- trigger:include:artifact to trigger a [dynamic child pipeline](https://docs.gitlab.com/pipelines/downstream_pipelines.md#dynamic-child-pipelines).
- trigger:include:component to trigger a child pipeline with a [CI/CD component](by-subject/gitlab/ci/gitlab-ci-components.md).
- trigger:include:inputs to set the [inputs](by-subject/gitlab/ci/gitlab-ci-inputs.md) when the downstream pipeline configuration
  uses spec:inputs.
- trigger:include:local for a path to a child pipeline configuration file when:
  - Combining [multiple child pipeline configuration files](https://docs.gitlab.com/pipelines/downstream_pipelines.md#combine-multiple-child-pipeline-configuration-files).
  - Combined with trigger:include:inputs to pass inputs to the child pipeline. For example:

    ```yaml
    staging-job:
      trigger:
        include:
          - local: path/to/child-pipeline.yml
            inputs:
              environment: staging
    ```
