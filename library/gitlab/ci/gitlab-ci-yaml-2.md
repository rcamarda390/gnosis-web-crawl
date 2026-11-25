---
title: "CI/CD YAML syntax reference: Keywords (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: Keywords (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-3.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: Keywords (cont. 2).

## Keywords (cont. 2)

  | Keyword                                       | Description |
  |:----------------------------------------------|:------------|
  | pages                             | Upload the result of a job to use with GitLab Pages. |
  | parallel                       | How many instances of a job should be run in parallel. |
  | release                         | Instructs the runner to generate a [release](by-subject/gitlab/user/gitlab-user-project-releases.md) object. |
  | resource_group           | Limit job concurrency. |
  | retry                             | When and how many times a job can be auto-retried in case of a failure. |
  | rules                             | List of conditions to evaluate and determine selected attributes of a job, and whether or not it's created. |
  | script                           | Shell script that is executed by a runner. |
  | run                                 | Run configuration that is executed by a runner. |
  | secrets                         | The CI/CD secrets the job needs. |
  | services                       | Use Docker services images. |
  | stage                             | Defines a job stage. |
  | start_in                       | Delay job execution for a specified duration. Requires when: delayed. |
  | tags                               | List of tags that are used to select a runner. |
  | timeout                         | Define a custom job-level timeout that takes precedence over the project-wide setting. |
  | trigger                         | Defines a downstream pipeline trigger. |
  | variables                 | Define CI/CD variables for individual jobs. |
  | when                               | When to run job. |

- [Deprecated keywords](https://docs.gitlab.com/ci/deprecated_keywords.md) that are no longer recommended for use.

## Global keywords

Some keywords are not defined in a job. These keywords control pipeline behavior
or import additional pipeline configuration.

## default

- Support for timeout [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/213634) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_default_timeout_inheritance. Disabled by default.

> [!flag]
> The availability of timeout in default is controlled by a feature flag.
> For more information, see the history.

You can set global defaults for some keywords. Each default keyword is copied to every job
that doesn't already have it defined.

Default configuration does not merge with job configuration. If the job already has a keyword defined,
the job keyword takes precedence and the default configuration for that keyword is not used.

Keyword type: Global keyword.

Supported values: These keywords can have custom defaults:

- after_script
- artifacts
- before_script
- cache
- hooks
- id_tokens
- image
- interruptible
- retry
- services
- tags
- timeout

Example of default:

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

- image: ruby:3.0 and retry: 2 are the default keywords for all jobs in the pipeline.
- The rspec job does not have image or retry defined, so it uses the defaults of
  image: ruby:3.0 and retry: 2.
- The rspec 2.7 job does not have retry defined, but it does have image explicitly defined.
  It uses the default retry: 2, but ignores the default image and uses the image: ruby:2.7
  defined in the job.

Additional details:

- Control inheritance of default keywords in jobs with inherit:default.
- Global defaults are not passed to [downstream pipelines](https://docs.gitlab.com/pipelines/downstream_pipelines.md),
  which run independently of the upstream pipeline that triggered the downstream pipeline.
