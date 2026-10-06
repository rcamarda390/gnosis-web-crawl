---
title: "CI/CD YAML syntax reference: `include` (cont. 8)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `include` (cont. 8)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-6", "gitlab-ci-yaml-8"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `include` (cont. 8).

## `include` (cont. 8)

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/351252) in GitLab 18.9 as an
  [experiment](../../policy/development_stages_support.md#experiment) with a
  [feature flag](../../administration/feature_flags/_index.md) named `ci_cache_remote_includes`.
  Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/235028) in GitLab 19.0. Feature flag `ci_cache_remote_includes` removed.

{{< /history >}}

Use `cache` with `include:remote` to cache the fetched remote file content and reduce HTTP requests.
When enabled, the remote file is cached for a specified time-to-live (TTL).
This caching improves pipeline performance for configurations that reuse the same remote includes.

Consider the trade-off between performance and freshness when setting cache durations.
Longer cache durations improve performance but might use stale content if the remote file changes frequently.

When `cache` is not defined, the remote file is fetched every time.

**Keyword type**: Global keyword.

**Supported values**:

- `true`: Enable caching with a default time-to-live (TTL) of 1 hour.
- A duration (string): Valid TTL duration strings use time units
  like `minutes`, `hours`, or `days` (minimum `1 minute`).

**Example of `include:cache`**:

```yaml
include:
  - remote: 'https://gitlab.com/example-project/-/raw/main/sample1.gitlab-ci.yml'
    cache: true
  - remote: 'https://gitlab.com/example-project/-/raw/main/sample2.gitlab-ci.yml'
    cache: '1 day'
```

**Additional details**:

- Caching is only available for `include:remote`.
- After the remote file is cached, the cached version
  continues to be used until the TTL expires, even if the remote file content changes.
- If you use [`integrity`](#includeintegrity) with `cache`, the integrity check is performed
  on every pipeline run, even when using cached content.

---

## `stages`

Use `stages` to define stages that contain groups of jobs. Use [`stage`](#stage)
in a job to configure the job to run in a specific stage.

If `stages` is not defined in the `.gitlab-ci.yml` file, the default pipeline stages are:

- [`.pre`](#stage-pre)
- `build`
- `test`
- `deploy`
- [`.post`](#stage-post)

The order of the items in `stages` defines the execution order for jobs:

- Jobs in the same stage run in parallel.
- Jobs in the next stage run after the jobs from the previous stage complete successfully.

If a pipeline contains only jobs in the `.pre` or `.post` stages, it does not run.
There must be at least one other job in a different stage.

**Keyword type**: Global keyword.

**Example of `stages`**:

```yaml
stages:
  - build
  - test
  - deploy
```

In this example:

1. All jobs in `build` execute in parallel.
1. If all jobs in `build` succeed, the `test` jobs execute in parallel.
1. If all jobs in `test` succeed, the `deploy` jobs execute in parallel.
1. If all jobs in `deploy` succeed, the pipeline is marked as `passed`.

If any job fails, the pipeline is marked as `failed` and jobs in later stages do not
start. Jobs in the current stage are not stopped and continue to run.

**Additional details**:

- If a job does not specify a [`stage`](#stage), the job is assigned the `test` stage.
- If a stage is defined but no jobs use it, the stage is not visible in the pipeline,
  which can help [compliance pipeline configurations](../../user/compliance/compliance_pipelines.md):
  - Stages can be defined in the compliance configuration but remain hidden if not used.
  - The defined stages become visible when developers use them in job definitions.

**Related topics**:

- To make a job start earlier and ignore the stage order, use the [`needs`](#needs) keyword.

---
