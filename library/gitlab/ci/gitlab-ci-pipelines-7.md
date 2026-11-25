---
title: "CI/CD pipelines: View pipelines"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD pipelines: View pipelines."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-pipelines.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-6.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-8.md
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD pipelines: View pipelines.

## View pipelines

To view all the pipelines that ran for your project:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.

You can filter the page by:

- Trigger author
- Branch name
- Status
- Tag
- Source

Select in the dropdown list in the upper right to display the pipeline IDs
(unique ID across the instance).
Select to display the pipeline IIDs (internal ID, unique across the project only).

To view the pipelines that relate to a specific merge request, go to the tab
in the merge request.

## Pipeline details

Select a pipeline to open the pipeline details page which shows every job in the pipeline.
From this page you can cancel a running pipeline, retry failed jobs, or delete a pipeline.

The pipeline details page displays a graph of all the jobs in the pipeline:

Pipeline detail page

You can use a standard URL to access the details for specific pipelines:

- gitlab.example.com/my-group/my-project/-/pipelines/latest: The details page
  for the latest pipeline for the most recent commit on the default branch in the project.
- gitlab.example.com/my-group/my-project/-/pipelines/<branch>/latest: The details page
  for the latest pipeline for the most recent commit on branch <branch> in the project.

#### Group jobs by stage or needs configuration

When you configure jobs with the [needs](by-subject/gitlab/ci/gitlab-ci-yaml.md) keyword, you have
two options for how to group the jobs in the pipeline details page. To group the jobs
by stage configuration, select in the section:

A pipeline graph showing jobs grouped under each stage

To group the jobs by [needs](by-subject/gitlab/ci/gitlab-ci-yaml.md) configuration, select.
You can optionally select to render lines between dependent jobs.

jobs grouped by job dependencies

Jobs in the leftmost column run first, and jobs that depend on them are grouped in the next columns.
In this example:

- lint-job is configured with needs: [] and depends on no jobs, so it displays in the first column,
  despite being in the test stage.
- test-job1 depends on build-job1, and test-job2 depends on both build-job1 and build-job2,
  so both test jobs display in the second column.
- Both deploy jobs depend on jobs in the second column (which themselves depend on other earlier jobs),
  so the deploy jobs display in the third column.

When you hover over a job in the view, every job that must run
before the selected job is highlighted:

pipeline dependency view on hover

## Pipeline mini graphs

Pipeline mini graphs take less space and can tell you at a quick glance if all jobs passed
or something failed. They show all related jobs for a single commit and the net result
of each stage of your pipeline. You can quickly see what failed and fix it.

The pipeline mini graph always groups jobs by stage, and displays throughout GitLab
when displaying pipeline or commit details.

Pipeline mini graph

Stages in pipeline mini graphs are expandable. Hover your mouse over each stage
to see the name and status, and select a stage to expand its jobs list.

## Downstream pipeline graphs

When a pipeline contains a job that triggers a [downstream pipeline](https://docs.gitlab.com/ci/downstream_pipelines.md),
you can see the downstream pipeline in the pipeline details view and mini graphs.

In the pipeline details view, a card displays for every triggered downstream pipeline
on the right of the pipeline graph. Hover over a card to see which job triggered the
downstream pipeline. Select a card to display the downstream pipeline to the right
of the pipeline graph.

In the pipeline mini graph, the status of every triggered downstream pipeline displays
as additional status icons to the right of the mini graph. Select a downstream pipeline
status icon to go to the detail page of that downstream pipeline.

## Pipeline success and duration charts

Pipeline analytics are available on the [ page](by-subject/gitlab/user/gitlab-user-analytics-ci-cd-analytics.md).

## Pipeline badges

Pipeline status and test coverage report badges are available and configurable for each project.
For information on adding pipeline badges to projects, see [Pipeline badges](https://docs.gitlab.com/ci/settings.md#pipeline-badges).
