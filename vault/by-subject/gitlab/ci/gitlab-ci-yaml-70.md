---
title: "CI/CD YAML syntax reference: `when` (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `when` (cont. 1)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-69", "gitlab-ci-yaml-71"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `when` (cont. 1).

## `when` (cont. 1)

- When evaluating the status of jobs for `on_success` and `on_failure`:
  - Jobs with [`allow_failure: true`](#allow_failure) in earlier stages are considered successful, even if they failed.
  - Skipped jobs in earlier stages, for example [manual jobs that have not been started](../jobs/job_control.md#create-a-job-that-must-be-run-manually),
    are considered successful.
- The default value for [`allow_failure`](#allow_failure) is `true` with `when: manual`. The default value
  changes to `false` with [`rules:when: manual`](#ruleswhen).

**Related topics**:

- `when` can be used with [`rules`](#rules) for more dynamic job control.
- `when` can be used with [`workflow`](#workflow) to control when a pipeline can start.

---

#### `manual_confirmation`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/18906) in GitLab 17.1.
- Support for environment stop jobs [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/479318) in GitLab 18.3.

{{< /history >}}

Use `manual_confirmation` with [`when: manual`](#when) to define a custom confirmation message for manual jobs.
If no manual job is defined with `when: manual`, this keyword has no effect.

Manual confirmation works with all manual jobs, including environment stop jobs that use
[`environment:action: stop`](#environmentaction).

**Keyword type**: Job keyword. You can use it only as part of a job.

**Supported values**:

- A string with the confirmation message.

**Example of `manual_confirmation`**:

```yaml
delete_job:
  stage: post-deployment
  script:
    - make delete
  when: manual
  manual_confirmation: 'Are you sure you want to delete this environment?'

stop_production:
  stage: cleanup
  script:
    - echo "Stopping production environment"
  environment:
    name: production
    action: stop
  when: manual
  manual_confirmation: "Are you sure you want to stop the production environment?"
```

---

## `start_in`

Use `start_in` to delay the execution of a job for a specified duration after the job is created.
You must configure `when: delayed` for the job.

**Keyword type**: Job keyword. You can use it only as part of a job.

**Possible inputs**: A period of time in seconds, minutes, or hours. Must be less than or equal to one week.
Examples of valid values:

- `'5'` (5 seconds)
- `'10 seconds'`
- `'30 minutes'`
- `'1 hour'`
- `'1 day'`

**Example of `start_in`**:

```yaml
deploy_production:
  stage: deploy
  script:
    - echo "Deploying to production"
  when: delayed
  start_in: 30 minutes
```

In this example, the `deploy_production` job starts 30 minutes after the previous stage completes.

**Additional details**:

- The timer starts when the job's stage begins, not when the previous job finishes.
- To manually start a delayed job immediately, select **Play** ({{< icon name="play" >}}) in the pipeline view.
- The minimum delay period is one second and the maximum delay is one week.
- `start_in` only works when [`when`](#when) is set to `delayed`. If you use any other value for `when`, the configuration is invalid.
  If a job uses `rules`, `start_in` and `when` must be defined in the `rules`, not at the job level.
  Otherwise, you receive a validation error: `config key may not be used with 'rules': start_in`.
- `start_in` is not supported with `workflow:rules`, but does not cause any syntax violation.

**Related topics**:

- [Run a job after a delay](../jobs/job_control.md#run-a-job-after-a-delay)

---
