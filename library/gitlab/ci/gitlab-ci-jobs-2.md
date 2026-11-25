---
title: "CI/CD Jobs: Set default values for job keywords"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/jobs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD Jobs: Set default values for job keywords."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-jobs.md
  - by-subject/gitlab/ci/gitlab-ci-jobs-3.md
---

# CI/CD Jobs

> Source: https://docs.gitlab.com/ci/jobs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use CI/CD Jobs: Set default values for job keywords.

## Set default values for job keywords

You can use the default keyword to set default job keywords and values, which are
used by default by all jobs in a pipeline.

For example:

```yaml
default:
  image: 'ruby:2.4'
  before_script:
    - echo Hello World

rspec-job:
  script: bundle exec rspec
```

When the pipeline runs, the job uses the default keywords:

```yaml
rspec-job:
  image: 'ruby:2.4'
  before_script:
    - echo Hello World
  script: bundle exec rspec
```

### Control the inheritance of default keywords and variables

You can control the inheritance of:

- [default keywords](by-subject/gitlab/ci/gitlab-ci-yaml.md) with [inherit:default](by-subject/gitlab/ci/gitlab-ci-yaml.md).
- [default variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) with [inherit:variables](by-subject/gitlab/ci/gitlab-ci-yaml.md).

For example:

```yaml
default:
  image: 'ruby:2.4'
  before_script:
    - echo Hello World

variables:
  DOMAIN: example.com
  WEBHOOK_URL: https://my-webhook.example.com

rubocop:
  inherit:
    default: false
    variables: false
  script: bundle exec rubocop

rspec:
  inherit:
    default: [image]
    variables: [WEBHOOK_URL]
  script: bundle exec rspec

capybara:
  inherit:
    variables: false
  script: bundle exec capybara

karma:
  inherit:
    default: true
    variables: [DOMAIN]
  script: karma
```

In this example:

- rubocop:
  - inherits: Nothing.
- rspec:
  - inherits: the default image and the WEBHOOK_URL variable.
  - does not inherit: the default before_script and the DOMAIN variable.
- capybara:
  - inherits: the default before_script and image.
  - does not inherit: the DOMAIN and WEBHOOK_URL variables.
- karma:
  - inherits: the default image and before_script, and the DOMAIN variable.
  - does not inherit: WEBHOOK_URL variable.

## View jobs in a pipeline

When you access a pipeline, you can see the related jobs for that pipeline.

The order of jobs in a pipeline depends on the type of pipeline graph.

- For [full pipeline graphs](by-subject/gitlab/ci/gitlab-ci-pipelines.md), jobs are sorted alphabetically by name.
- For [pipeline mini graphs](by-subject/gitlab/ci/gitlab-ci-pipelines.md), jobs are sorted by status severity
  with failed jobs appearing first, and then alphabetically by name.

Selecting an individual job shows you its [job log](https://docs.gitlab.com/ci/job_logs.md), and allows you to:

- Cancel the job.
- Retry the job, if it failed.
- Run the job again, if it passed.
- Erase the job log.

## View project jobs

- Offering: GitLab.com, GitLab Self-Managed

- Job name filter [added](https://gitlab.com/gitlab-org/gitlab/-/issues/387547) as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md) on GitLab.com and GitLab Self-Managed in GitLab 17.3 [with feature flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named populate_and_use_build_names_table for the API and fe_search_build_by_name for the UI. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/512149) in GitLab 18.5. Feature flags populate_and_use_build_names_table and fe_search_build_by_name removed.
- Job kind filter [added](https://gitlab.com/gitlab-org/gitlab/-/issues/555434) in GitLab 18.3.

To view jobs that ran in a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Build > Jobs.

You can filter the list by job status, source, name, and kind.

> [!note]
> The filter by name returns jobs created in the last 30 days. This retention period applies to both UI and API filtering.

By default, the filter shows only build jobs. To view trigger jobs, clear the filter, then select Kind > Trigger.

> [!note]
> The Kind filter is available only for project jobs. It is not available in the Admin area.
