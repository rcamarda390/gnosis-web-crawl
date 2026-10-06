---
title: "CI/CD variables: Restrict pipeline variables"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/variables
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD variables: Restrict pipeline variables."
relates_to: ["gitlab-ci-variables", "gitlab-ci-variables-7", "gitlab-ci-variables-9"]
---

# CI/CD variables

> Source: https://docs.gitlab.com/ci/variables · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD variables: Restrict pipeline variables.

## Restrict pipeline variables

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/440338) in GitLab 17.1.
- For GitLab.com, setting defaults [updated for all new projects in new namespaces](https://gitlab.com/gitlab-org/gitlab/-/issues/502382)
  to `no_one_allowed` for `ci_pipeline_variables_minimum_override_role` in GitLab 17.7.

{{< /history >}}

You can limit who can run pipelines with pipeline variables to specific user roles.
When users with a lower role try to use pipeline variables, they receive an
`Insufficient permissions to set pipeline variables` error message.

Prerequisites:

- You must have the Maintainer role in the project. If the minimum role was previously set to `owner`
  or `no_one_allowed`, then you must have the Owner role in the project.

To limit the use of pipeline variables to only the Maintainer role and higher:

- Go to **Settings** > **CI/CD** > **Variables**.
- Under **Minimum role to use pipeline variables**, select one of:
  - `no_one_allowed`: No pipelines can run with pipeline variables.
    Default for new projects in new namespaces on GitLab.com.
    After the setting is at this value, only the Owner role can change it.
  - `owner`: Only users with the Owner role can run pipelines with pipeline variables.
    After the setting is at this value, only the Owner role can change it.
  - `maintainer`: Only users with the Maintainer or Owner role can run pipelines with pipeline variables.
    Default when not specified on GitLab Self-Managed and GitLab Dedicated.
  - `developer`: Only users with the Developer, Maintainer, or Owner role can run pipelines with pipeline variables.

You can also use [the projects API](../../api/projects.md#update-a-project) to set
the role for the `ci_pipeline_variables_minimum_override_role` setting.

## Restrict pipeline variables (cont. 1)

This restriction does not affect CI/CD variables from the project or group settings.
Most jobs can still use the `variables` keyword in the YAML configuration.
Jobs that use the `trigger` keyword to start a [multi-project pipeline](../pipelines/downstream_pipelines.md#multi-project-pipelines)
cannot, because these jobs pass their variables to the downstream pipeline as pipeline variables.

For these jobs:

- The setting in the downstream project applies. GitLab checks the user's role in the
  downstream project. Their role in the upstream project has no effect.
- If their role is lower than the minimum role set in the downstream project, the trigger job
  fails with an `Insufficient permissions to set pipeline variables` error, and GitLab does not
  create the downstream pipeline.
- A trigger job that passes no variables is not restricted. Trigger jobs inherit
  [default `variables`](../yaml/_index.md#default-variables), so a job with no `variables`
  keyword can still pass variables. To prevent this, use
  [`inherit:variables: false`](../yaml/_index.md#inheritvariables).
- The restriction also applies to variables forwarded with
  [`trigger:forward:pipeline_variables`](../pipelines/downstream_pipelines.md#control-what-type-of-variables-to-forward-to-downstream-pipelines).
  This forwarding is disabled by default.

Jobs that trigger a [parent-child pipeline](../pipelines/downstream_pipelines.md#parent-child-pipelines)
in the same project are not restricted by this setting.

#### Enable pipeline variable restriction for multiple projects

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/514242) in GitLab 18.4.

{{< /history >}}

For groups with many projects, you can disable pipeline variables
in all projects that don't use them. This option sets the
**Minimum role to use pipeline variables** setting to `no_one_allowed` for projects
that have never used pipeline variables.

Prerequisites:

- You must have the Owner role for the group.
