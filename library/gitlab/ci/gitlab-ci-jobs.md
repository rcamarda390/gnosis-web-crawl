---
title: "CI/CD Jobs"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/jobs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD Jobs."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-jobs-2.md
---

# CI/CD Jobs

> Source: https://docs.gitlab.com/ci/jobs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use CI/CD Jobs.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

CI/CD jobs are the fundamental elements of a [GitLab CI/CD pipeline](by-subject/gitlab/ci/gitlab-ci-pipelines.md).
Jobs are configured in the .gitlab-ci.yml file with a list of commands to execute
to accomplish tasks like building, testing, or deploying code.

Jobs:

- Execute on a [runner](by-subject/gitlab/ci/gitlab-ci-runners.md), for example in a Docker container.
- Run independently from other jobs.
- Have a [job log](https://docs.gitlab.com/ci/job_logs.md) with the full execution log for the job.

Jobs are defined with [YAML keywords](by-subject/gitlab/ci/gitlab-ci-yaml.md) that define all aspects
of the job's execution, including keywords that:

- Control [how](https://docs.gitlab.com/ci/job_control.md) and [when](https://docs.gitlab.com/ci/job_rules.md) jobs run.
- Group jobs together in collections called [stages](by-subject/gitlab/ci/gitlab-ci-yaml.md).
  Stages run in sequence, while all jobs in a stage can run in parallel.
- Define [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md) for flexible configuration.
- Define [caches](https://docs.gitlab.com/caching/_index.md) to speed up job execution.
- Save files as [artifacts](https://docs.gitlab.com/ci/job_artifacts.md) which can be used by other jobs.

## Add a job to a pipeline

To add a job to a pipeline, add it into your .gitlab-ci.yml file. The job must:

- Be defined at the top-level of the YAML configuration.
- Have a unique job name.
- Have either a [script](by-subject/gitlab/ci/gitlab-ci-yaml.md) section defining commands to run,
  or a [trigger](by-subject/gitlab/ci/gitlab-ci-yaml.md) section to trigger a [downstream pipeline](https://docs.gitlab.com/pipelines/downstream_pipelines.md)
  to run.

For example:

```yaml
my-ruby-job:
  script:
    - bundle install
    - bundle exec my_ruby_command

my-shell-script-job:
  script:
    - my_shell_script.sh
```

### Job names

You can't use these keywords as job names:

- image
- services
- stages
- before_script
- after_script
- variables
- cache
- include
- pages:deploy configured for a deploy stage

Additionally, these names are valid when quoted, but are
not recommended as they can make pipeline configuration unclear:

- "true":
- "false":
- "nil":

Job names must be 255 characters or fewer.

Use unique names for your jobs. If multiple jobs have the same name in a file,
only one is added to the pipeline, and it's difficult to predict which one is chosen.
If the same job name is used in one or more included files,
[parameters are merged](https://docs.gitlab.com/yaml/includes.md#override-included-configuration-values).

### Hide a job

To temporarily disable a job without deleting it from the configuration
file, add a period (.) to the start of the job name. Hidden jobs do not need to contain
the script or trigger keywords, but must contain valid YAML configuration.

For example:

```yaml
.hidden_job:
  script:
    - run test
```

Hidden jobs are not processed by GitLab CI/CD, but they can be used as templates
for reusable configuration with:

- The [extends keyword](https://docs.gitlab.com/yaml/yaml_optimization.md#use-extends-to-reuse-configuration-sections).
- [YAML anchors](https://docs.gitlab.com/yaml/yaml_optimization.md#anchors).
