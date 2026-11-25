---
title: "CI/CD YAML syntax reference: tags"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: tags."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-62.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-64.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: tags.

## tags

Use tags to select a specific runner from the list of all runners that are
available for the project.

When you register a runner, you can specify the runner's tags, for
example ruby, postgres, or development. To pick up and run a job, a runner must
be assigned every tag listed in the job.

Job configuration and default configuration does not merge together.
If the pipeline has default:tags defined, and the job also has tags,
the job configuration takes precedence and the default configuration is not used.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- An array of tag names, which are case-sensitive.
- An empty array ([]), to remove tags inherited from default:tags or extends.
  Only runners configured to run untagged jobs can run the job.
- CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of tags:

```yaml
job:
  tags:
    - ruby
    - postgres
```

In this example, only runners with both the ruby and postgres tags can run the job.

Additional details:

- The number of tags must be less than 50.

Related topics:

- [Use tags to control which jobs a runner can run](by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md)
- [Select different runner tags for each parallel matrix job](https://docs.gitlab.com/jobs/job_control.md#select-different-runner-tags-for-each-parallel-matrix-job)
- Runner tags for hosted runners:
  - [Hosted runners on Linux](https://docs.gitlab.com/runners/hosted_runners/linux.md)
  - [GPU-enabled hosted runners](https://docs.gitlab.com/runners/hosted_runners/gpu_enabled.md)
  - [Hosted runners on macOS](https://docs.gitlab.com/runners/hosted_runners/macos.md)
  - [Hosted runners on Windows](https://docs.gitlab.com/runners/hosted_runners/windows.md)

## timeout

Use timeout to configure a timeout for a specific job. If the job runs for longer
than the timeout, the job fails.

The job-level timeout can be longer than the [project timeout](https://docs.gitlab.com/pipelines/settings.md#set-a-limit-for-how-long-jobs-can-run),
but can't be longer than the [runner's timeout](by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md).

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values: A period of time written in natural language. For example, these are all equivalent:

- 3600 seconds
- 60 minutes
- one hour

Example of timeout:

```yaml
build:
  script: build.sh
  timeout: 3 hours 30 minutes

test:
  script: rspec
  timeout: 3h 30m
```

Additional details:

- You can set a default timeout for all jobs with default.
  Jobs that define their own timeout use that value instead.

## trigger

Use trigger to declare that a job is a "trigger job" which starts a
[downstream pipeline](https://docs.gitlab.com/pipelines/downstream_pipelines.md) that is either:

- [A multi-project pipeline](https://docs.gitlab.com/pipelines/downstream_pipelines.md#multi-project-pipelines).
- [A child pipeline](https://docs.gitlab.com/pipelines/downstream_pipelines.md#parent-child-pipelines).

Trigger jobs can use only a limited set of GitLab CI/CD configuration keywords.
The keywords available for use in trigger jobs are:

- allow_failure.
- extends.
- needs, but not needs:project.
- [only and except](https://docs.gitlab.com/ci/deprecated_keywords.md#only--except).
- parallel.
- rules.
- stage.
- trigger.
- variables.
- when (only with a value of on_success, on_failure, always, or manual).
- resource_group.
- environment.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- For multi-project pipelines, the path to the downstream project. CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file)
  but not [job-only variables](https://docs.gitlab.com/variables/predefined_variables.md#variable-availability).
  Alternatively, use trigger:project.
- For child pipelines, use trigger:include.

Example of trigger:

```yaml
trigger-multi-project-pipeline:
  trigger: my-group/my-project
```

Additional details:
