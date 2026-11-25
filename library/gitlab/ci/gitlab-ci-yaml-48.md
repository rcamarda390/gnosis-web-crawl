---
title: "CI/CD YAML syntax reference: retry (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: retry (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-47.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-49.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: retry (cont. 2).

## retry (cont. 2)

- runner_configuration_error: Retry if the job failed because of a CI/CD or runner configuration error, for example an invalid image or tag, an incompatible pull policy, or a misconfigured runner.
- runner_external_dependency_failure: Retry if the runner could not reach an external dependency like an image registry because of a network or DNS problem.
- runner_interrupted: Retry if the runner was interrupted while the job was running, for example by a restart, shutdown, or host reclamation.
- runner_unsupported: Retry if the runner is unsupported.
- stale_schedule: Retry if a delayed job could not be executed.
- job_execution_timeout: Retry if the script exceeded the maximum execution time set for the job.
  Deprecated in GitLab 19.1. Retries on either server_timeout_running or server_timeout_canceling.
  Use those values instead.
- server_timeout_running: Retry when a running job exceeds its maximum
  execution time and server-side timeout enforcement drops the job.
- server_timeout_canceling: Retry when a canceling job exceeds its maximum
  execution time and server-side timeout enforcement drops the job during cancellation.
- archived_failure: Retry if the job is archived and can't be run.
- unmet_prerequisites: Retry if the job failed to complete prerequisite tasks.
- scheduler_failure: Retry if the scheduler failed to assign the job to a runner.
- data_integrity_failure: Retry if there is an unknown job problem.

Example of retry:when (single failure type):

```yaml
test:
  script: rspec
  retry:
    max: 2
    when: runner_system_failure
```

If there is a failure other than a runner system failure, the job is not retried.

Example of retry:when (array of failure types):

```yaml
test:
  script: rspec
  retry:
    max: 2
    when:
      - runner_system_failure
      - stuck_pending_with_matching_runners
      - stuck_pending_no_matching_runners
      - no_updates_running
```

#### retry:exit_codes

## retry (cont. 3)

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/430037) in GitLab 16.10 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_retry_on_exit_codes. Disabled by default.
- [Enabled on GitLab.com and GitLab Self-Managed](https://gitlab.com/gitlab-org/gitlab/-/issues/430037) in GitLab 16.11.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/452412) in GitLab 17.5. Feature flag ci_retry_on_exit_codes removed.

Use retry:exit_codes with retry:max to retry jobs for only specific failure cases.
retry:max is the maximum number of retries, like retry, and can be
0, 1, or 2.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- A single exit code.
- An array of exit codes.

Example of retry:exit_codes:

```yaml
test_job_1:
  script:
    - echo "Run a script that results in exit code 1. This job isn't retried."
    - exit 1
  retry:
    max: 2
    exit_codes: 137

test_job_2:
  script:
    - echo "Run a script that results in exit code 137. This job will be retried."
    - exit 137
  retry:
    max: 1
    exit_codes:
      - 255
      - 137
```

Related topics:

You can specify the number of [retry attempts for certain stages of job execution](by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md)
using variables.
