---
title: "CI/CD pipelines: Run a pipeline manually (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD pipelines: Run a pipeline manually (cont. 1)."
relates_to: ["gitlab-ci-pipelines", "gitlab-ci-pipelines-2", "gitlab-ci-pipelines-4"]
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD pipelines: Run a pipeline manually (cont. 1).

## Run a pipeline manually (cont. 1)

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/323097) in GitLab 17.2 [with a feature flag](../../administration/feature_flags/_index.md) named `ci_show_manual_variables_in_pipeline`. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/505440) in GitLab 18.4 with a project setting. Feature flag `ci_show_manual_variables_in_pipeline` removed.

{{< /history >}}

You can see all variables that are specified when the pipeline runs manually.

Prerequisites:

- You must have the Owner role for the project.

The required role depends on what you want to do:

| Action | Minimum role |
|--------|-------------|
| View variable names | Guest |
| View variable values | Developer |
| Configure visibility setting | Owner |

> [!warning]
> When you turn on this setting, users with the Developer role can view variable values that might contain sensitive information from any manual pipeline run. For sensitive data like credentials or tokens, use [protected variables](../variables/_index.md#protect-a-cicd-variable) or [external secrets management](../secrets/_index.md) instead of manual pipeline variables.

To view manual pipeline variables:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **CI/CD**.
1. Select **Display pipeline variables**.
1. Go to **Build** > **Pipelines** and select a pipeline that was run manually.
1. Select the **Manual Variables** tab.

Variable values are masked by default. If you have the Developer, Maintainer, or Owner role,
you can select the eye icon to reveal values.

#### Prefill variables in manual pipelines

{{< history >}}

- Markdown rendering on the **Run pipeline** page [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/441474) in GitLab 17.11.

{{< /history >}}

## Run a pipeline manually (cont. 2)

You can use the [`description` and `value`](../yaml/_index.md#variablesdescription)
keywords to [define pipeline-level (global) variables](../variables/_index.md#define-a-cicd-variable-in-the-gitlab-ciyml-file)
that are prefilled when running a pipeline manually. Use the description to explain
information such as what the variable is used for, and what the acceptable values are.
You can use Markdown in the description.

Job-level variables cannot be pre-filled.

In manually-triggered pipelines, the **New pipeline** page displays all pipeline-level variables
that have a `description` defined in the `.gitlab-ci.yml` file. The description displays
below the variable.

You can change the prefilled value, which [overrides the value](../variables/_index.md#use-pipeline-variables) for that single pipeline run.
Any variables overridden by using this process are [expanded](../variables/_index.md#allow-cicd-variable-expansion)
and not [masked](../variables/_index.md#mask-a-cicd-variable).
If you do not define a `value` for the variable in the configuration file, the variable name is still listed,
but the value field is blank.

For example:

```yaml
variables:
  DEPLOY_CREDENTIALS:
    description: "The deployment credentials."
  DEPLOY_ENVIRONMENT:
    description: "Select the deployment target. Valid options are: 'canary', 'staging', 'production', or a stable branch of your choice."
    value: "canary"
```

In this example:

- `DEPLOY_CREDENTIALS` is listed in the **New pipeline** page, but with no value set.
  The user is expected to define the value each time the pipeline is run manually.
- `DEPLOY_ENVIRONMENT` is pre-filled in the **New pipeline** page with `canary` as the default value,
  and the message explains the other options.
