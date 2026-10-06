---
title: "CI/CD variables: Allow CI/CD variable expansion"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/variables
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD variables: Allow CI/CD variable expansion."
relates_to: ["gitlab-ci-variables", "gitlab-ci-variables-5", "gitlab-ci-variables-7"]
---

# CI/CD variables

> Source: https://docs.gitlab.com/ci/variables · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD variables: Allow CI/CD variable expansion.

## Allow CI/CD variable expansion

{{< history >}}

- **Expand variable** option [disabled](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/209144) by default in GitLab 18.6.

{{< /history >}}

You can set a variable to treat values with the `$` character as a reference to another variable.
When the pipeline runs, the reference expands to use the value of the referenced variable.

CI/CD variables defined in the UI are not expanded by default. For CI/CD variables defined in
the `.gitlab-ci.yml` file, control variable expansion with the [`variables:expand` keyword](../yaml/_index.md#variablesexpand).

Prerequisites:

- You must have the same role or access level as required to [add a CI/CD variable in the UI](#define-a-cicd-variable-in-the-ui).

To enable variable expansion for the variable:

1. For the project or group, go to **Settings** > **CI/CD**.
1. Expand **Variables**.
1. Next to the variable you do not want expanded, select **Edit**.
1. Select the **Expand variable reference** checkbox.
1. Select **Update variable**.

> [!note]
> Do not [mask](#mask-a-cicd-variable) a variable value if you want to use variable expansion.
> If both masking and variable expansion are combined, character limitations prevent
> the use of the `$` to reference other variables.

## CI/CD variable precedence

You can define CI/CD variables with the same name in more than one place.
When a job runs, GitLab uses the value from the source with the highest precedence.
The highest-precedence value that exists overrides all lower-precedence values.

From highest to lowest, the order of precedence is:

## CI/CD variable precedence (cont. 1)

1. Variables defined in a
   [pipeline execution policy](../../user/application_security/policies/pipeline_execution_policies.md#cicd-variables)
   or a [scan execution policy](../../user/application_security/policies/scan_execution_policies.md).
   These variables apply only to the jobs a policy adds to a pipeline, not to the other jobs in the
   pipeline.
1. Manual job variables, set when you run a manual job.
1. [Pipeline variables](#use-pipeline-variables), from:
   - The **Run pipeline** page
   - A pipeline schedule
   - The pipelines API
   - The triggers API
   - The `ci.variable` push option
   - An upstream pipeline
1. [Project variables](#for-a-project).
1. [Group variables](#for-a-group). If the same variable name exists in a group and its subgroups,
   the job uses the value from the closest subgroup. For example, if you have
   `Group > Subgroup 1 > Subgroup 2 > Project`, the variable defined in `Subgroup 2` takes precedence.
1. [Instance variables](#for-an-instance).
1. Variables from [`dotenv` reports](dotenv_variables.md#pass-variables-to-later-jobs) in jobs
   listed in `dependencies` or `needs`.
1. Variables in the `.gitlab-ci.yml` file, from highest to lowest precedence:
   1. [`rules:variables`](../yaml/_index.md#rulesvariables) in the job.
   1. `variables` in the job.
   1. [`workflow:rules:variables`](../yaml/_index.md#workflowrulesvariables).
   1. [Default `variables`](../yaml/_index.md#default-variables) at the top level of the file.
1. [Deployment variables](predefined_variables.md#deployment-variables).
1. [Predefined variables](predefined_variables.md). Not all predefined variables have the lowest
   precedence. You cannot override `CI_ENVIRONMENT_ID`, `CI_ENVIRONMENT_SLUG`, `CI_ENVIRONMENT_URL`,
   or `CI_PAGES_URL`.

For example, your project has a `DEPLOY_TARGET` project variable set to `production`, and this
`.gitlab-ci.yml` file:
