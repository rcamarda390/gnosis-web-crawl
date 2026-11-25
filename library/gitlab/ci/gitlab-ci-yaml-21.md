---
title: "CI/CD YAML syntax reference: before_script"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: before_script."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-20.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-22.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: before_script.

## before_script

Use before_script to define commands that should run before each job's
script commands, but after artifacts are restored.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values: A string or an array of strings, including:

- Single line commands.
- Long commands [split over multiple lines](https://docs.gitlab.com/ci/script.md#split-long-commands).
- [YAML anchors](https://docs.gitlab.com/ci/yaml_optimization.md#yaml-anchors-for-scripts).

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of before_script:

```yaml
job:
  before_script:
    - echo "Execute this command before any 'script:' commands."
  script:
    - echo "This command executes after the job's 'before_script' commands."
```

Additional details:

- Scripts you specify in before_script are concatenated with any scripts you specify
  in the main script. The combined scripts execute together in a single shell.
- Using before_script at the top level, but not in the default section, [is deprecated](https://docs.gitlab.com/ci/deprecated_keywords.md#globally-defined-image-services-cache-before_script-after_script).

Related topics:

- [Use before_script with default](https://docs.gitlab.com/ci/script.md#set-a-default-before_script-or-after_script-for-all-jobs)
  to define a default array of commands that should run before the script commands in all jobs.
  - Job configuration and default configuration does not merge together.
    If the pipeline has default:before_script defined, and the job also has before_script,
    the job configuration takes precedence and the default configuration is not used.
- You can [ignore non-zero exit codes](https://docs.gitlab.com/ci/script.md#ignore-non-zero-exit-codes).
- [Use color codes with before_script](https://docs.gitlab.com/ci/script.md#add-color-codes-to-script-output)
  to make job logs easier to review.
- [Create custom collapsible sections](https://docs.gitlab.com/jobs/job_logs.md#create-custom-collapsible-sections)
  to simplify job log output.

## cache

- [Updated](https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/5543) in GitLab Runner 18.1. During the caching process,
  symlinks are no longer followed, which happened in some edge cases with previous GitLab Runner versions.

Use cache to specify a list of files and directories to
cache between jobs. You can only use paths that are in the local working copy.

Caches are:

- Shared between pipelines and jobs.
- By default, not shared between [protected](https://docs.gitlab.com/user/project/repository/branches/protected.md) and unprotected branches.
- Restored before artifacts.
- Limited to a maximum of four [different caches](https://docs.gitlab.com/caching/_index.md#use-multiple-caches).

You can [disable caching for specific jobs](https://docs.gitlab.com/caching/_index.md#disable-cache-for-specific-jobs),
for example to override:

- A default cache defined with default.
- The configuration for a job added with include.

Job configuration and default configuration does not merge together.
If the pipeline has default:cache defined, and the job also has cache,
the job configuration takes precedence and the default configuration is not used.

For more information about caches, see [Caching in GitLab CI/CD](https://docs.gitlab.com/caching/_index.md).

Using cache at the top level, but not in the default section, is [deprecated](https://docs.gitlab.com/ci/deprecated_keywords.md#globally-defined-image-services-cache-before_script-after_script).

#### cache:paths

Use the cache:paths keyword to choose which files or directories to cache.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- An array of paths relative to the project directory ($CI_PROJECT_DIR).
  You can use wildcards that use [glob](https://en.wikipedia.org/wiki/Glob_(programming)) and
  [doublestar.Glob](https://pkg.go.dev/github.com/bmatcuk/doublestar@v1.2.2?tab=doc#Match) patterns.

[CI/CD variables](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file) are supported.
