---
title: "CI/CD YAML syntax reference: workflow"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: workflow."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-7.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-9.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: workflow.

## workflow

Use [workflow](https://docs.gitlab.com/ci/workflow.md) to control pipeline behavior.

You can use some [predefined CI/CD variables](https://docs.gitlab.com/variables/predefined_variables.md) in
workflow configuration, but not variables that are only defined when jobs start.

Related topics:

- [workflow: rules examples](https://docs.gitlab.com/ci/workflow.md#workflow-rules-examples)
- [Switch between branch pipelines and merge request pipelines](https://docs.gitlab.com/ci/workflow.md#switch-between-branch-pipelines-and-merge-request-pipelines)

#### workflow:auto_cancel:on_new_commit

Use workflow:auto_cancel:on_new_commit to configure the behavior of
the [auto-cancel redundant pipelines](https://docs.gitlab.com/pipelines/settings.md#auto-cancel-redundant-pipelines) feature.

Supported values:

- conservative: Cancel the pipeline, but only if no jobs with interruptible: false have started yet. Default when not defined.
- interruptible: Cancel only jobs with interruptible: true.
- none: Do not auto-cancel any jobs.

Example of workflow:auto_cancel:on_new_commit:

```yaml
workflow:
  auto_cancel:
    on_new_commit: interruptible

job1:
  interruptible: true
  script: sleep 60

job2:
  interruptible: false  # Default when not defined.
  script: sleep 60
```

In this example:

- When a new commit is pushed to a branch, GitLab creates a new pipeline and job1 and job2 start.
- If a new commit is pushed to the branch before the jobs complete, only job1 is canceled.

#### workflow:auto_cancel:on_job_failure

Use workflow:auto_cancel:on_job_failure to configure which jobs should be canceled as soon as one job fails.

Supported values:

- all: Cancel the pipeline and all running jobs as soon as one job fails.
- none: Do not auto-cancel any jobs.

Example of workflow:auto_cancel:on_job_failure:

```yaml
stages: [stage_a, stage_b]

workflow:
  auto_cancel:
    on_job_failure: all

job1:
  stage: stage_a
  script: sleep 60

job2:
  stage: stage_a
  script:
    - sleep 30
    - exit 1

job3:
  stage: stage_b
  script:
    - sleep 30
```

## workflow (cont. 1)

In this example, if job2 fails, job1 is canceled if it is still running and job3 does not start.

Related topics:

- [Auto-cancel the parent pipeline from a downstream pipeline](https://docs.gitlab.com/pipelines/downstream_pipelines.md#auto-cancel-the-parent-pipeline-from-a-downstream-pipeline)

#### workflow:name

- Long names are truncated at 255 characters, [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/632045) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_truncate_workflow_name. Enabled by default.

You can use name in workflow: to define a name for pipelines.

All pipelines are assigned the defined name. Any leading or trailing spaces in the name are removed.

Supported values:

- A string.
- [CI/CD variables](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).
- A combination of both.

Examples of workflow:name:

A pipeline name with a predefined variable:

```yaml
workflow:
  name: 'Pipeline for branch: $CI_COMMIT_BRANCH'
```

A configuration with different pipeline names depending on the pipeline conditions:

```yaml
variables:
  PROJECT1_PIPELINE_NAME: 'Default pipeline name'  # A default is not required

workflow:
  name: '$PROJECT1_PIPELINE_NAME'
  rules:
    - if: '$CI_MERGE_REQUEST_LABELS =~ /pipeline:run-in-ruby3/'
      variables:
        PROJECT1_PIPELINE_NAME: 'Ruby 3 pipeline'
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
      variables:
        PROJECT1_PIPELINE_NAME: 'MR pipeline: $CI_MERGE_REQUEST_SOURCE_BRANCH_NAME'
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH  # For default branch pipelines, use the default name
```

Additional details:
