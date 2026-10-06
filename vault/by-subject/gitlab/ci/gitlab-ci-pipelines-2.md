---
title: "CI/CD pipelines: Configure a pipeline"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD pipelines: Configure a pipeline."
relates_to: ["gitlab-ci-pipelines", "gitlab-ci-pipelines-3"]
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD pipelines: Configure a pipeline.

## Configure a pipeline

Pipelines and their component jobs and stages are defined with [YAML keywords](../yaml/_index.md)
in the CI/CD pipeline configuration file for each project. When editing CI/CD configuration
in GitLab, you should use the [pipeline editor](../pipeline_editor/_index.md).

You can also configure specific aspects of your pipelines through the GitLab UI:

- [Pipeline settings](settings.md) for each project.
- [Pipeline schedules](schedules.md).
- [Custom CI/CD variables](../variables/_index.md#for-a-project).

If you use VS Code to edit your GitLab CI/CD configuration, the [GitLab for VS Code extension](../../editor_extensions/visual_studio_code/_index.md)
helps you [validate your configuration](../../editor_extensions/visual_studio_code/cicd.md#test-gitlab-cicd-configuration)
and [view your pipeline status](../../editor_extensions/visual_studio_code/cicd.md#monitor-and-manage-pipelines).

## Run a pipeline manually

{{< history >}}

- **Run pipeline** name [changed](https://gitlab.com/gitlab-org/gitlab/-/issues/482718) to **New pipeline** in GitLab 17.7.
- **Inputs** option [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/525504) in GitLab 17.11 [with a feature flag](../../administration/feature_flags/_index.md) named `ci_inputs_for_pipelines`. Enabled by default.
- **Inputs** option [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/536548) in GitLab 18.1. Feature flag `ci_inputs_for_pipelines` removed.

{{< /history >}}

Pipelines can be manually executed, with predefined or manually-specified [variables](../variables/_index.md).

You might do this if the results of a pipeline (for example, a code build) are required outside the standard
operation of the pipeline.

To execute a pipeline manually:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Build** > **Pipelines**.
1. Select **New pipeline**.
1. In the **Run for branch name or tag** field, select the branch or tag to run the pipeline for.
1. Optional. Enter any:
   - [Inputs](../inputs/_index.md) required for the pipeline to run. Default values for inputs are prefilled,
     but can be modified. Input values must follow the expected type.
   - [CI/CD variables](../variables/_index.md). You can configure variables to have their
     [values prefilled in the form](#prefill-variables-in-manual-pipelines). Using inputs to
     control pipeline behavior offers improved security and flexibility over CI/CD variables.
1. Select **New pipeline**.

The pipeline now executes the jobs as configured.

#### View manual pipeline variables

{{< history >}}
