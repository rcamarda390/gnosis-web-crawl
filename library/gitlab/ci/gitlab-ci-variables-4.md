---
title: "CI/CD variables: Mask a CI/CD variable"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/variables
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD variables: Mask a CI/CD variable."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-variables.md
  - by-subject/gitlab/ci/gitlab-ci-variables-3.md
  - by-subject/gitlab/ci/gitlab-ci-variables-5.md
---

# CI/CD variables

> Source: https://docs.gitlab.com/ci/variables · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD variables: Mask a CI/CD variable.

## Mask a CI/CD variable

> [!warning]
> Masking a CI/CD variable is not a guaranteed way to prevent malicious users from
> accessing variable values. To ensure security of sensitive information,
> consider using [GitLab Secrets Manager](by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager.md),
> [external secrets](by-subject/gitlab/ci/gitlab-ci-secrets.md), or file type variables
> to prevent commands such as env or printenv from printing secret variables.

You can mask a CI/CD variable for a project, group, or instance to prevent
its value from appearing in job logs. When a job outputs the value of a
masked variable, the value is replaced with [MASKED] in the job log.
In some cases, the [MASKED] value could be followed by x characters as well.

Prerequisites:

- You must have the same role or access level as required to add a CI/CD variable in the UI.

To mask a variable:

1. For the group, project, or in the area, select >.
1. Expand.
1. Next to the variable you want to protect, select.
1. Under, select.
1. Recommended. Clear the  checkbox.
   If variable expansion is enabled, the only non-alphanumeric characters you can use in
   the variable value are: _, :, @, -, +, ., ~, =, /, and ~.
   When the setting is disabled, all characters can be used.
1. Select.

The value of the variable must:

- Be a single line with no spaces.
- Be 8 characters or longer.
- Not match the name of an existing predefined or custom CI/CD variable.

If a process outputs the value in a slightly modified way, the value can't be masked.
For example, if the shell adds  \  to escape special characters, the value isn't masked:

- Example masked variable value: My[value]
- This output would not be masked: My\[value\]

When CI_DEBUG_SERVICES is enabled, the variable value might be revealed. For more information, see
[service container logging](https://docs.gitlab.com/services/_index.md#capturing-service-container-logs).

## Hide a CI/CD variable

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/29674) in GitLab 17.4 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_hidden_variables. Enabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/165843) in GitLab 17.6. Feature flag ci_hidden_variables removed.

In addition to masking, you can also prevent the value of CI/CD variables from being revealed
in the settings page. Hiding a variable is only possible when creating a new variable,
you cannot update an existing variable to be hidden.

Prerequisites:

- You must have the same role or access level as required to add a CI/CD variable in the UI.
- The variable value must match the requirements for masked variables.

To hide a variable, select in the section when
you add a new CI/CD variable in the UI.
After you save the variable, the variable can be used in CI/CD pipelines, but cannot
be revealed in the UI again.

## Protect a CI/CD variable

You can configure a project, group, or instance CI/CD variable to be available
only to pipelines that run on [protected branches](https://docs.gitlab.com/user/project/repository/branches/protected.md)
or [protected tags](https://docs.gitlab.com/user/project/protected_tags.md).

Merged results pipelines and merge request pipelines can [optionally access protected variables](https://docs.gitlab.com/pipelines/merge_request_pipelines.md#control-access-to-protected-variables-and-runners).

Prerequisites:

- You must have the same role or access level as required to add a CI/CD variable in the UI.

To set a variable as protected:

1. For the project or group, go to >.
1. Expand.
1. Next to the variable you want to protect, select.
1. Select the checkbox.
1. Select.

The variable is available for all subsequent pipelines.
