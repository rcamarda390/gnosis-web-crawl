---
title: "CI/CD variables: Define a CI/CD variable in the UI"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/variables
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD variables: Define a CI/CD variable in the UI."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-variables.md
  - by-subject/gitlab/ci/gitlab-ci-variables-3.md
---

# CI/CD variables

> Source: https://docs.gitlab.com/ci/variables · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD variables: Define a CI/CD variable in the UI.

## Define a CI/CD variable in the UI

Sensitive variables like tokens or passwords should be stored in the settings in the UI,
not in the .gitlab-ci.yml file.

By default, pipelines from forked projects can't access the CI/CD variables available to the parent project.
If you [run a merge request pipeline in the parent project for a merge request from a fork](https://docs.gitlab.com/pipelines/merge_request_pipelines.md#run-pipelines-in-the-parent-project),
all variables become available to the pipeline.

## For a project

- Default visibility [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/195494) from to in GitLab 18.3.

You can add CI/CD variables to a project's settings. Projects can have a maximum of 8000 CI/CD variables.

Prerequisites:

- You must be a project member with the Maintainer role.

To add or update variables in the project settings:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. Select and fill in the details:
   - : Must be one line, with no spaces, using only letters, numbers, or _.
   - : The value is limited to 10,000 characters, but also bounded by any limits in the
     runner's operating system. The value has extra limitations if is set to 
     or.
   - : Variable (default) or File.
   - : Optional. (*), a specific [environment](by-subject/gitlab/ci/gitlab-ci-environments.md),
     or a wildcard environment scope.
   - Optional. If selected, the variable is only available in pipelines
     that run on protected branches or protected tags.
   - : Select, (default), or.
   - : Optional. If selected, the variable can reference another variable.
     It is not possible to reference another variable if is set to or.

Alternatively, project variables can be added [by using the API](https://docs.gitlab.com/api/project_level_variables.md).

## For a group

- Default visibility [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/195494) from to in GitLab 18.3.

You can make a CI/CD variable available to all projects in a group. Groups can have a maximum of 30000 CI/CD variables.

Prerequisites:

- You must be a group member with the Owner role.

To add a group variable:

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. Expand.
1. Select and fill in the details:
   - : Must be one line, with no spaces, using only letters, numbers, or _.
   - : The value is limited to 10,000 characters, but also bounded by any limits in the
     runner's operating system. The value has extra limitations if is set to 
     or.
   - : Variable (default) or File.
   - Optional. If selected, the variable is only available in pipelines
     that run on protected branches or protected tags.
   - : Select, (default),.
   - : Optional. If selected, the variable can reference another variable.
     It is not possible to reference another variable if is set to or.

The group variables that are available in a project are listed in the project's
 > > section. Variables from subgroups are recursively inherited.

Alternatively, group variables can be added [by using the API](https://docs.gitlab.com/api/group_level_variables.md).

#### Environment scope

- Tier: Premium, Ultimate

To set a group CI/CD variable to only be available for certain environments:

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. Expand.
1. To the right of the variable, select .
1. For, select (*), a specific [environment](by-subject/gitlab/ci/gitlab-ci-environments.md),
   or a wildcard environment scope.
