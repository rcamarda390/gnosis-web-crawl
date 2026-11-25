---
title: "CI/CD YAML syntax reference: artifacts (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: artifacts (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-17.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-19.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: artifacts (cont. 2).

## artifacts (cont. 2)

This example stores all files in binaries/, but not *.o files located in
subdirectories of binaries/.

Additional details:

- artifacts:exclude paths are not searched recursively.
- Files matched by artifacts:untracked can be excluded using
  artifacts:exclude too.

Related topics:

- [Exclude files from job artifacts](https://docs.gitlab.com/jobs/job_artifacts.md#without-excluded-files).

#### artifacts:expire_in

Use expire_in to specify how long [job artifacts](https://docs.gitlab.com/jobs/job_artifacts.md) are stored before
they expire and are deleted. The expire_in setting does not affect:

- Artifacts from the latest job, unless keeping the latest job artifacts is disabled
  [for the project](https://docs.gitlab.com/jobs/job_artifacts.md#keep-artifacts-from-most-recent-successful-jobs)
  or [instance-wide](https://docs.gitlab.com/administration/settings/continuous_integration.md#keep-artifacts-from-latest-successful-pipelines).

After their expiry, artifacts are deleted hourly by default (using a cron job), and are not
accessible anymore.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values: The expiry time. If no unit is provided, the time is in seconds.
Valid values include:

- '42'
- 42 seconds
- 3 mins 4 sec
- 2 hrs 20 min
- 2h20min
- 6 mos 1 day
- 47 yrs 6 mos and 4d
- 3 weeks and 2 days
- never

Example of artifacts:expire_in:

```yaml
job:
  artifacts:
    expire_in: 1 week
```

Additional details:

## artifacts (cont. 3)

- The expiration time period begins when the artifact is uploaded and stored on GitLab.
  If the expiry time is not defined, it defaults to the [instance wide setting](https://docs.gitlab.com/administration/settings/continuous_integration.md#set-default-artifacts-expiration).
- To override the expiration date and protect artifacts from being automatically deleted:
  - Select Keep on the job page.
  - Set the value of expire_in to never.
- If the expiry time is too short, jobs in later stages of a long pipeline might try to fetch
  expired artifacts from earlier jobs. If the artifacts are expired, jobs that try to fetch
  them fail with a [could not retrieve the needed artifacts error](https://docs.gitlab.com/jobs/job_artifacts_troubleshooting.md#error-message-this-job-could-not-start-because-it-could-not-retrieve-the-needed-artifacts).
  Set the expiry time to be longer, or use dependencies in later jobs
  to ensure they don't try to fetch expired artifacts.
- artifacts:expire_in doesn't affect GitLab Pages deployments. To configure Pages deployments' expiry, use pages.expire_in.

#### artifacts:expose_as

Use the artifacts:expose_as keyword to
[expose artifacts in the merge request UI](https://docs.gitlab.com/jobs/job_artifacts.md#link-to-job-artifacts-in-the-merge-request-ui).

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- The name to display in the merge request UI for the artifacts download link.
  Must be combined with artifacts:paths.

Example of artifacts:expose_as:

```yaml
test:
  script: ["echo 'test' > file.txt"]
  artifacts:
    expose_as: 'artifact 1'
    paths: ['file.txt']
```

Additional details:
