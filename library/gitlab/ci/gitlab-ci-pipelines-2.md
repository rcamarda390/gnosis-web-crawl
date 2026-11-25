---
title: "CI/CD pipelines: Configure a pipeline"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD pipelines: Configure a pipeline."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-pipelines.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-3.md
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD pipelines: Configure a pipeline.

## Configure a pipeline

Pipelines and their component jobs and stages are defined with [YAML keywords](by-subject/gitlab/ci/gitlab-ci-yaml.md)
in the CI/CD pipeline configuration file for each project. When editing CI/CD configuration
in GitLab, you should use the [pipeline editor](https://docs.gitlab.com/pipeline_editor/_index.md).

You can also configure specific aspects of your pipelines through the GitLab UI:

- [Pipeline settings](https://docs.gitlab.com/ci/settings.md) for each project.
- [Pipeline schedules](https://docs.gitlab.com/ci/schedules.md).
- [Custom CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md).

If you use VS Code to edit your GitLab CI/CD configuration, the [GitLab for VS Code extension](https://docs.gitlab.com/editor_extensions/visual_studio_code/_index.md)
helps you [validate your configuration](https://docs.gitlab.com/editor_extensions/visual_studio_code/cicd.md#test-gitlab-cicd-configuration)
and [view your pipeline status](https://docs.gitlab.com/editor_extensions/visual_studio_code/cicd.md#monitor-and-manage-pipelines).

## Run a pipeline manually

- Run pipeline name [changed](https://gitlab.com/gitlab-org/gitlab/-/issues/482718) to New pipeline in GitLab 17.7.
- Inputs option [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/525504) in GitLab 17.11 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_inputs_for_pipelines. Enabled by default.
- Inputs option [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/536548) in GitLab 18.1. Feature flag ci_inputs_for_pipelines removed.

Pipelines can be manually executed, with predefined or manually-specified [variables](by-subject/gitlab/ci/gitlab-ci-variables.md).

You might do this if the results of a pipeline (for example, a code build) are required outside the standard
operation of the pipeline.

To execute a pipeline manually:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Select.
1. In the field, select the branch or tag to run the pipeline for.
1. Optional. Enter any:
   - [Inputs](by-subject/gitlab/ci/gitlab-ci-inputs.md) required for the pipeline to run. Default values for inputs are prefilled,
     but can be modified. Input values must follow the expected type.
   - [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md). You can configure variables to have their
     values prefilled in the form. Using inputs to
     control pipeline behavior offers improved security and flexibility over CI/CD variables.
1. Select.

The pipeline now executes the jobs as configured.

#### View manual pipeline variables

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/323097) in GitLab 17.2 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_show_manual_variables_in_pipeline. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/505440) in GitLab 18.4 with a project setting. Feature flag ci_show_manual_variables_in_pipeline removed.

You can see all variables that are specified when the pipeline runs manually.

Prerequisites:
