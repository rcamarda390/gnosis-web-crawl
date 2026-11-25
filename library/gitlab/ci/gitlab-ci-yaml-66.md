---
title: "CI/CD YAML syntax reference: trigger (cont. 5)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: trigger (cont. 5)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-65.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-67.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: trigger (cont. 5).

## trigger (cont. 5)

- mirror: Mirrors the status of the downstream pipeline exactly.
- depend: Not recommended, use mirror instead. The trigger job status shows failed, success,
  or running, depending on the downstream pipeline status. See additional details.

Example of trigger:strategy:

```yaml
trigger_job:
  trigger:
    include: path/to/child-pipeline.yml
    strategy: mirror
```

In this example, jobs from subsequent stages wait for the triggered pipeline to
successfully complete before starting.

Additional details:

- [Optional manual jobs](https://docs.gitlab.com/jobs/job_control.md#types-of-manual-jobs) in the downstream pipeline
  do not affect the status of the downstream pipeline or the upstream trigger job.
  The downstream pipeline can complete successfully without running any optional manual jobs.
- By default, jobs in later stages do not start until the trigger job completes.
- [Blocking manual jobs](https://docs.gitlab.com/jobs/job_control.md#types-of-manual-jobs) in the downstream pipeline
  must run before the trigger job is marked as successful or failed.
- When using strategy:depend (no longer recommended, use strategy:mirror instead):
  - The trigger job shows running if the downstream pipeline status is
    waiting for manual action due to manual jobs.
  - If the downstream pipeline has a failed job, but the job uses allow_failure: true,
    the downstream pipeline is considered successful and the trigger job shows success.

#### trigger:forward

Use trigger:forward to specify what to forward to the downstream pipeline. You can control
what is forwarded to both [parent-child pipelines](https://docs.gitlab.com/pipelines/downstream_pipelines.md#parent-child-pipelines)
and [multi-project pipelines](https://docs.gitlab.com/pipelines/downstream_pipelines.md#multi-project-pipelines).

Forwarded variables do not get forwarded again in nested downstream pipelines by default,
unless the nested downstream trigger job also uses trigger:forward.

Supported values:

## trigger (cont. 6)

- yaml_variables: true (default), or false. When true, variables defined
  in the trigger job are passed to downstream pipelines. This includes both
  default variables that jobs inherit, and variables defined directly
  in the trigger job's variables block.
- pipeline_variables: true or false (default). When true, [pipeline variables](by-subject/gitlab/ci/gitlab-ci-variables.md)
  are passed to the downstream pipeline. This includes variables from manual pipeline runs,
  scheduled pipelines, and dotenv variables
  from jobs listed in needs.

Example of trigger:forward:

[Run this pipeline manually](by-subject/gitlab/ci/gitlab-ci-pipelines.md), with
the CI/CD variable MYVAR = my value:

```yaml
variables: # default variables for each job
  VAR: value

---

# Default behavior:
---

# - VAR is passed to the child
---

# - MYVAR is not passed to the child
child1:
  trigger:
    include: .child-pipeline.yml

---

# Forward pipeline variables:
---

# - VAR is passed to the child
---

# - MYVAR is passed to the child
child2:
  trigger:
    include: .child-pipeline.yml
    forward:
      pipeline_variables: true

---

# Do not forward YAML variables:
---

# - VAR is not passed to the child
---

# - MYVAR is not passed to the child
child3:
  trigger:
    include: .child-pipeline.yml
    forward:
      yaml_variables: false
```

Additional details:

## trigger (cont. 7)

- CI/CD variables forwarded to downstream pipelines with trigger:forward are [pipeline variables](by-subject/gitlab/ci/gitlab-ci-variables.md),
  which have high precedence. If a variable with the same name is defined in the downstream pipeline,
  that variable is usually overwritten by the forwarded variable.
- forward:yaml_variables also affects CI/CD variables in a trigger:include path.
  For more information, see
  [Variable in a trigger:include path is empty or has an unexpected value](https://docs.gitlab.com/pipelines/downstream_pipelines_troubleshooting.md#variable-in-a-triggerinclude-path-is-empty-or-has-an-unexpected-value).
