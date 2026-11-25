---
title: "CI/CD YAML syntax reference: retry"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: retry."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-46.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-48.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: retry.

## retry

Use retry to configure how many times a job is retried if it fails.
If not defined, defaults to 0 and jobs do not retry.

When a job fails, the job is processed up to two more times, until it succeeds or
reaches the maximum number of retries.

By default, all failure types cause the job to be retried. Use retry:when or retry:exit_codes
to select which failures to retry on.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- 0 (default), 1, or 2.

Example of retry:

```yaml
test:
  script: rspec
  retry: 2

test_advanced:
  script:
    - echo "Run a script that results in exit code 137."
    - exit 137
  retry:
    max: 2
    when: runner_system_failure
    exit_codes: 137
```

test_advanced is retried up to 2 times if the exit code is 137 or if it had
a runner system failure.

#### retry:when

Use retry:when with retry:max to retry jobs for only specific failure cases.
retry:max is the maximum number of retries, like retry, and can be
0, 1, or 2.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- A single failure type, or an array of one or more failure types:

## retry (cont. 1)

- always: Retry on any failure (default).
- unknown_failure: Retry when the failure reason is unknown.
- script_failure: Retry when:
  - The script failed.
  - The runner failed to pull the Docker image. For docker, docker+machine, kubernetes [executors](https://docs.gitlab.com/runner/executors/).
  - Introduced in GitLab 19.1, some failures are changed from script_failure to the more accurate runner_configuration_error.
- api_failure: Retry on API failure.
- stuck_or_timeout_failure: Retry when the job gets stuck or times out. Deprecated in GitLab 19.1.
  Retries on any of stuck_pending_with_matching_runners, stuck_pending_no_matching_runners,
  no_updates_running, or no_updates_canceling. Use those values instead.
  In GitLab 19.0 and later, this reason is preserved for historical data only.
  New jobs use one of the more specific reasons listed below instead. To retry
  jobs in these cases, also configure the new reasons.
- stuck_pending_with_matching_runners: Retry when the job remains in the
  pending state for an extended period, even though matching runners are available.
- stuck_pending_no_matching_runners: Retry when the job remains in the
  pending state because no runners match the job's requirements
  (for example, tags or protected status).
- no_updates_running: Retry when the job is in the running state but shows
  no activity for an extended period, for example because the job script hangs
  or the runner loses connectivity.
- no_updates_canceling: Retry when the job is in the canceling state but
  shows no activity for an extended period.
- runner_system_failure: Retry if there is a runner system failure (for example, job setup failed).
  - Introduced in GitLab 19.1, some failures are changed from runner_system_failure to the more accurate runner_external_dependency_failure or runner_interrupted.
