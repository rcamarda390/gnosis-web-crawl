---
title: "Get started with GitLab CI/CD: CI/CD variables"
category: general
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Get started with GitLab CI/CD: CI/CD variables."
relates_to:
  - by-subject/gitlab/general/gitlab-ci.md
---

# Get started with GitLab CI/CD

> Source: https://docs.gitlab.com/ci · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Get started with GitLab CI/CD: CI/CD variables.

## CI/CD variables

Use CI/CD variables to customize jobs by making values defined elsewhere accessible to jobs.
You can hard-code CI/CD variables in your .gitlab-ci.yml file, set them in your project settings,
or generate them dynamically. You can define them for the project, group, or instance.

The following types of variables are available:

- Custom variables: Variables that you create and manage in the UI, API, or configuration files.
- Predefined variables: Variables that GitLab automatically sets to provide information about the current job, pipeline, and environment.

You can configure variables with security settings:

- Protected variables: Restrict access to jobs running on protected branches or tags.
- Masked variables: Hide variable values in job logs to prevent sensitive information from being exposed.

For more information, see:

- [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md)

## CI/CD expressions

CI/CD expressions use the `$[[ ]]` syntax and are validated when you create a pipeline.
You can also validate expressions in the pipeline editor before committing changes.

Expressions enable dynamic configuration based on different contexts:

- Inputs context (`$[[ inputs.INPUT_NAME ]]`): Access typed parameters passed into configuration files with include:inputs or when a new pipeline is run
- Matrix context (`$[[ matrix.IDENTIFIER ]]`): Access matrix values in job dependencies to create 1:1 mappings between matrix jobs

For more information, see:

- [CI expressions](https://docs.gitlab.com/yaml/expressions.md)

## Step 4: Use CI/CD components

A CI/CD component is a reusable pipeline configuration unit.
Use a CI/CD component to compose an entire pipeline configuration or a small part of a larger pipeline.

You can add a component to your pipeline configuration with include:component.

Reusable components help reduce duplication, improve maintainability, and promote consistency across projects.
Create a component project and publish it to the CI/CD Catalog to share your component across multiple projects.

GitLab also has CI/CD component templates for common tasks and integrations.

For more information, see:

- [CI/CD components](by-subject/gitlab/ci/gitlab-ci-components.md)
