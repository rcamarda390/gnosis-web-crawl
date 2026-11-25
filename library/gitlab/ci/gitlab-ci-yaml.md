---
title: "CI/CD YAML syntax reference"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml-2.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

This document lists the configuration options for the GitLab .gitlab-ci.yml file.
This file is where you define the CI/CD jobs that make up your pipeline.

- If you are already familiar with [basic CI/CD concepts](by-subject/gitlab/general/gitlab-ci.md), try creating
  your own .gitlab-ci.yml file by following a tutorial that demonstrates a [basic](https://docs.gitlab.com/quick_start/_index.md)
  or [complex](https://docs.gitlab.com/quick_start/tutorial.md) pipeline.
- For a collection of examples, see [GitLab CI/CD examples](https://docs.gitlab.com/examples/_index.md).
- To view a large .gitlab-ci.yml file used in an enterprise, see the
  [.gitlab-ci.yml file for gitlab](https://gitlab.com/gitlab-org/gitlab/-/blob/master/.gitlab-ci.yml).

When you are editing your .gitlab-ci.yml file, you can validate it with the
[CI Lint](https://docs.gitlab.com/ci/lint.md) tool.

GitLab CI/CD configuration uses YAML formatting, so the order of keywords is not important
unless otherwise specified.

Use [CI/CD expressions](https://docs.gitlab.com/ci/expressions.md) for more dynamic pipeline configuration options.

## Keywords

A GitLab CI/CD pipeline configuration includes:

- Global keywords that configure pipeline behavior:

  | Keyword                           | Description |
  |-----------------------------------|:------------|
  | default             | Custom default values for job keywords. |
  | include             | Import configuration from other YAML files. |
  | stages               | The names and order of the pipeline stages. |
  | variables | Define default CI/CD variables for all jobs in the pipeline. |
  | workflow           | Control what types of pipeline run. |

- Header keywords

  | Keyword         | Description |
  |-----------------|:------------|
  | spec | Define specifications for external configuration files. |

- [Jobs](by-subject/gitlab/ci/gitlab-ci-jobs.md) configured with job keywords:

## Keywords (cont. 1)

  | Keyword                                       | Description |
  |:----------------------------------------------|:------------|
  | after_script               | Override a set of commands that are executed after job. |
  | allow_failure             | Allow job to fail. A failed job does not cause the pipeline to fail. |
  | artifacts                     | List of files and directories to attach to a job on success. |
  | before_script             | Override a set of commands that are executed before job. |
  | cache                             | List of files that should be cached between subsequent runs. |
  | coverage                       | Code coverage settings for a given job. |
  | dast_configuration   | Use configuration from DAST profiles on a job level. |
  | dependencies               | Restrict which artifacts are passed to a specific job by providing a list of jobs to fetch artifacts from. |
  | description                 | Short text that explains the purpose of the job. |
  | environment                 | Name of an environment to which the job deploys. |
  | extends                         | Configuration entries that this job inherits from. |
  | identity                       | Authenticate with third party services using identity federation. |
  | image                             | Use Docker images. |
  | inherit                         | Select which global defaults all jobs inherit. |
  | interruptible             | Defines if a job can be canceled when made redundant by a newer run. |
  | manual_confirmation | Define a custom confirmation message for a manual job. |
  | needs                             | Execute jobs earlier than the stage ordering. |
