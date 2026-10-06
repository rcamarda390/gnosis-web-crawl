---
title: "CI/CD YAML syntax reference: Keywords (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: Keywords (cont. 2)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-3"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: Keywords (cont. 2).

## Keywords (cont. 2)

  | Keyword                                       | Description |
  |:----------------------------------------------|:------------|
  | [`pages`](#pages)                             | Upload the result of a job to use with GitLab Pages. |
  | [`parallel`](#parallel)                       | How many instances of a job should be run in parallel. |
  | [`release`](#release)                         | Instructs the runner to generate a [release](../../user/project/releases/_index.md) object. |
  | [`resource_group`](#resource_group)           | Limit job concurrency. |
  | [`retry`](#retry)                             | When and how many times a job can be auto-retried in case of a failure. |
  | [`rules`](#rules)                             | List of conditions to evaluate and determine selected attributes of a job, and whether or not it's created. |
  | [`script`](#script)                           | Shell script that is executed by a runner. |
  | [`run`](#run)                                 | Run configuration that is executed by a runner. |
  | [`secrets`](#secrets)                         | The CI/CD secrets the job needs. |
  | [`services`](#services)                       | Use Docker services images. |
  | [`stage`](#stage)                             | Defines a job stage. |
  | [`start_in`](#start_in)                       | Delay job execution for a specified duration. Requires `when: delayed`. |
  | [`tags`](#tags)                               | List of tags that are used to select a runner. |
  | [`timeout`](#timeout)                         | Define a custom job-level timeout that takes precedence over the project-wide setting. |
  | [`trigger`](#trigger)                         | Defines a downstream pipeline trigger. |
  | [`variables`](#job-variables)                 | Define CI/CD variables for individual jobs. |
  | [`when`](#when)                               | When to run job. |

## Keywords (cont. 3)

- [Deprecated keywords](deprecated_keywords.md) that are no longer recommended for use.

---

## Global keywords

Some keywords are not defined in a job. These keywords control pipeline behavior
or import additional pipeline configuration.

---

## `default`

You can set global defaults for some keywords. Each default keyword is copied to every job
that doesn't already have it defined.

Default configuration does not merge with job configuration. If the job already has a keyword defined,
the job keyword takes precedence and the default configuration for that keyword is not used.

**Keyword type**: Global keyword.

**Supported values**: These keywords can have custom defaults:

- [`after_script`](#after_script)
- [`artifacts`](#artifacts)
- [`before_script`](#before_script)
- [`cache`](#cache)
- [`hooks`](#hooks)
- [`id_tokens`](#id_tokens)
- [`image`](#image)
- [`interruptible`](#interruptible)
- [`retry`](#retry)
- [`services`](#services)
- [`tags`](#tags)

**Example of `default`**:

```yaml
default:
  image: ruby:3.0
  retry: 2

rspec:
  script: bundle exec rspec

rspec 2.7:
  image: ruby:2.7
  script: bundle exec rspec
```

In this example:

- `image: ruby:3.0` and `retry: 2` are the default keywords for all jobs in the pipeline.
- The `rspec` job does not have `image` or `retry` defined, so it uses the defaults of
  `image: ruby:3.0` and `retry: 2`.
- The `rspec 2.7` job does not have `retry` defined, but it does have `image` explicitly defined.
  It uses the default `retry: 2`, but ignores the default `image` and uses the `image: ruby:2.7`
  defined in the job.

**Additional details**:

- Control inheritance of default keywords in jobs with [`inherit:default`](#inheritdefault).
- Global defaults are not passed to [downstream pipelines](../pipelines/downstream_pipelines.md),
  which run independently of the upstream pipeline that triggered the downstream pipeline.

---
