---
title: "CI/CD YAML syntax reference: artifacts"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: artifacts."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-16.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-18.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: artifacts.

## artifacts

- [Updated](https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/5543) in GitLab Runner 18.1. During the caching process,
  symlinks are no longer followed, which happened in some edge cases with previous GitLab Runner versions.

Use artifacts to specify which files to save as [job artifacts](https://docs.gitlab.com/jobs/job_artifacts.md).
Job artifacts are a list of files and directories that are
attached to the job when it succeeds, fails, or always.

The artifacts are sent to GitLab after the job finishes. They are
available for download in the GitLab UI if the size is smaller than the
[maximum artifact size](by-subject/gitlab/user/gitlab-user-gitlab-com.md).

By default, jobs in later stages automatically download all the artifacts created
by jobs in earlier stages. You can control artifact download behavior in jobs with
dependencies.

When using the needs keyword, jobs can only download
artifacts from the jobs defined in the needs configuration.

Job artifacts are only collected for successful jobs by default, and
artifacts are restored after caches.

Job configuration and default configuration does not merge together.
If the pipeline has default:artifacts defined, and the job also has artifacts,
the job configuration takes precedence and the default configuration is not used.

[Read more about artifacts](https://docs.gitlab.com/jobs/job_artifacts.md).

#### artifacts:paths

Paths are relative to the project directory ($CI_PROJECT_DIR) and can't directly
link outside it.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

## artifacts (cont. 1)

- An array of file paths, relative to the project directory.
- You can use wildcards that use [glob](https://en.wikipedia.org/wiki/Glob_(programming)) patterns and [doublestar.Glob](https://pkg.go.dev/github.com/bmatcuk/doublestar@v1.2.2?tab=doc#Match) patterns.
- For GitLab Pages job:
  - In [GitLab 17.10 and later](https://gitlab.com/gitlab-org/gitlab/-/issues/428018),
    the pages.publish path is automatically appended to artifacts:paths,
    so you don't need to specify it again.
  - In [GitLab 17.10 and later](https://gitlab.com/gitlab-org/gitlab/-/issues/428018),
    when the pages.publish path is not specified,
    the public directory is automatically appended to artifacts:paths.

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of artifacts:paths:

```yaml
job:
  artifacts:
    paths:
      - binaries/
      - .config
```

This example creates an artifact with .config and all the files in the binaries directory.

Additional details:

- If not used with artifacts:name, the artifacts file
  is named artifacts, which becomes artifacts.zip when downloaded.

Related topics:

- To restrict which jobs a specific job fetches artifacts from, see dependencies.
- [Create job artifacts](https://docs.gitlab.com/jobs/job_artifacts.md#create-job-artifacts).

#### artifacts:exclude

Use artifacts:exclude to prevent files from being added to an artifacts archive.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- An array of file paths, relative to the project directory.
- You can use wildcards that use [glob](https://en.wikipedia.org/wiki/Glob_(programming)) or
  [doublestar.PathMatch](https://pkg.go.dev/github.com/bmatcuk/doublestar@v1.2.2?tab=doc#PathMatch) patterns.

Example of artifacts:exclude:

```yaml
artifacts:
  paths:
    - binaries/
  exclude:
    - binaries/**/*.o
```
