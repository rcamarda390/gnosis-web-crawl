---
title: "CI/CD pipelines: Run a pipeline by using a URL query string"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD pipelines: Run a pipeline by using a URL query string."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-pipelines.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-3.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-5.md
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD pipelines: Run a pipeline by using a URL query string.

## Run a pipeline by using a URL query string

- inputs parameter [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/553383) in GitLab 19.6.

You can use a query string to pre-populate the page. For example, the query string
.../pipelines/new?ref=my_branch&var[foo]=bar&file_var[file_foo]=file_bar&inputs[environment]=production pre-populates the
 page with:

- field: my_branch.
- section:
  - Variable:
    - Key: foo
    - Value: bar
  - File:
    - Key: file_foo
    - Value: file_bar
- section:
  - environment input: production

The format of the pipelines/new URL is:

```plaintext
.../pipelines/new?ref=<branch>&var[<variable_key>]=<value>&file_var[<file_key>]=<value>&inputs[<input_name>]=<value>
```

The following parameters are supported:

- ref: specify the branch to populate the field with.
- var: specify a Variable variable.
- file_var: specify a File variable.
- inputs: specify the value of a [pipeline input](by-subject/gitlab/ci/gitlab-ci-inputs.md) defined in the pipeline configuration.
  Values for boolean and number inputs are converted to the input's type.
  For array inputs, use a JSON array or a comma-separated list, for example
  inputs[regions]=["eu","us"] or inputs[regions]=eu,us.
  Inputs that are not defined in the pipeline configuration are ignored.

For each var, file_var, or inputs parameter, a key and value are required.

## Add manual interaction to your pipeline

[Manual jobs](https://docs.gitlab.com/jobs/job_control.md#create-a-job-that-must-be-run-manually)
allow you to require manual interaction before moving forward in the pipeline.

You can do this straight from the pipeline graph. Select to execute that particular job.

For example, your pipeline can start automatically, but require a manual action to
[deploy to production](by-subject/gitlab/ci/gitlab-ci-environments-deployments.md).
In the following example, the production stage has a job with a manual action:

Pipeline graph that shows four stages: build, test, canary, and production. First three stages show completed jobs with green checkmarks, while production stage shows a pending deploy job.

#### Start all manual jobs in a stage

If a stage contains only manual jobs, you can start all the jobs at the same time
by selecting above the stage. If the stage contains
non-manual jobs, the option is not displayed.
