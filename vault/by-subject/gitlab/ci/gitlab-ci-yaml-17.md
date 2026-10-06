---
title: "CI/CD YAML syntax reference: `allow_failure` (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `allow_failure` (cont. 1)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-16", "gitlab-ci-yaml-18"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `allow_failure` (cont. 1).

## `allow_failure` (cont. 1)

Use `allow_failure:exit_codes` to control when a job should be
allowed to fail. The job is `allow_failure: true` for any of the listed exit codes,
and `allow_failure` false for any other exit code.

**Keyword type**: Job keyword. You can use it only as part of a job.

**Supported values**:

- A single exit code.
- An array of exit codes.

**Example of `allow_failure`**:

```yaml
test_job_1:
  script:
    - echo "Run a script that results in exit code 1. This job fails."
    - exit 1
  allow_failure:
    exit_codes: 137

test_job_2:
  script:
    - echo "Run a script that results in exit code 137. This job is allowed to fail."
    - exit 137
  allow_failure:
    exit_codes:
      - 137
      - 255
```

---

## `artifacts`

{{< history >}}

- [Updated](https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/5543) in GitLab Runner 18.1. During the caching process,
  `symlinks` are no longer followed, which happened in some edge cases with previous GitLab Runner versions.

{{< /history >}}

Use `artifacts` to specify which files to save as [job artifacts](../jobs/job_artifacts.md).
Job artifacts are a list of files and directories that are
attached to the job when it [succeeds, fails, or always](#artifactswhen).

The artifacts are sent to GitLab after the job finishes. They are
available for download in the GitLab UI if the size is smaller than the
[maximum artifact size](../../user/gitlab_com/_index.md#cicd).

By default, jobs in later stages automatically download all the artifacts created
by jobs in earlier stages. You can control artifact download behavior in jobs with
[`dependencies`](#dependencies).

When using the [`needs`](#needs) keyword, jobs can only download
artifacts from the jobs defined in the `needs` configuration.

Job artifacts are only collected for successful jobs by default, and
artifacts are restored after [caches](#cache).

Job configuration and default configuration does not merge together.
If the pipeline has [`default:artifacts`](#default) defined, and the job also has `artifacts`,
the job configuration takes precedence and the default configuration is not used.

[Read more about artifacts](../jobs/job_artifacts.md).

---

#### `artifacts:paths`

Paths are relative to the project directory (`$CI_PROJECT_DIR`) and can't directly
link outside it.

**Keyword type**: Job keyword. You can use it only as part of a job or in the
[`default` section](#default).

**Supported values**:
