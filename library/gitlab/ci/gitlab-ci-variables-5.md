---
title: "CI/CD variables: Use file type CI/CD variables"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/variables
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD variables: Use file type CI/CD variables."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-variables.md
  - by-subject/gitlab/ci/gitlab-ci-variables-4.md
  - by-subject/gitlab/ci/gitlab-ci-variables-6.md
---

# CI/CD variables

> Source: https://docs.gitlab.com/ci/variables · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD variables: Use file type CI/CD variables.

## Use file type CI/CD variables

All predefined CI/CD variables and variables defined in the .gitlab-ci.yml file
are "variable" type (["variable_type": "env_var" in the API](https://docs.gitlab.com/api/project_level_variables.md)).

Variable type variables:

- Consist of a key and value pair.
- Are made available in jobs as environment variables, with:
  - The CI/CD variable key as the environment variable name.
  - The CI/CD variable value as the environment variable value.

Project, group, and instance CI/CD variables are "variable" type by default, but can
optionally be set as a "file" type ("variable_type": "file" in the API).
File type variables:

- Consist of a key, value, and file.
- Are made available in jobs as environment variables, with:
  - The CI/CD variable key as the environment variable name.
  - The CI/CD variable value saved to a temporary file.
  - The path to the temporary file as the environment variable value.

Use file type CI/CD variables for tools that need a file as input.

For example, the AWS CLI and kubectl are both tools that use File type variables for configuration.
If you are using kubectl with:

- A variable with a key of KUBE_URL and https://example.com as the value.
- A file type variable with a key of KUBE_CA_PEM and a certificate as the value.

Pass KUBE_URL as a --server option, which accepts a variable, and pass $KUBE_CA_PEM
as a --certificate-authority option, which accepts a path to a file:

```shell
kubectl config set-cluster e2e --server="$KUBE_URL" --certificate-authority="$KUBE_CA_PEM"
```

#### Use a .gitlab-ci.yml variable as a file type variable

You cannot set a CI/CD variable defined in the .gitlab-ci.yml file
as a file type variable. If you have a tool that requires a file path as an input,
but you want to use a variable defined in the .gitlab-ci.yml:

- Run a command that saves the value of the variable in a file.
- Use that file with your tool.

For example:

## Use file type CI/CD variables (cont. 1)

```yaml
variables:
  SITE_URL: "https://gitlab.example.com"

job:
  script:
    - echo "$SITE_URL" > "site-url.txt"
    - mytool --url-file="site-url.txt"
```

## Allow CI/CD variable expansion

- Expand variable option [disabled](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/209144) by default in GitLab 18.6.
- Expanded variable size limit [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/265796) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_variable_expansion_size_limit. Enabled by default.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

You can set a variable to treat values with the $ character as a reference to another variable.
When the pipeline runs, the reference expands to use the value of the referenced variable.

Expanded references can add at most 10 MiB to a job's variables. If a job goes over this limit,
pipeline creation fails with the error expanded variables exceed the limit of 10 MiB at variable <name> .
Keywords that expand variables, like environment, have the same limit for each value.
A value over the limit is not expanded.

CI/CD variables defined in the UI are not expanded by default. For CI/CD variables defined in
the .gitlab-ci.yml file, control variable expansion with the [variables:expand keyword](by-subject/gitlab/ci/gitlab-ci-yaml.md).

Prerequisites:

- You must have the same role or access level as required to add a CI/CD variable in the UI.

To enable variable expansion for the variable:

1. For the project or group, go to >.
1. Expand.
1. Next to the variable you do not want expanded, select.
1. Select the checkbox.
1. Select.

> [!note]
> Do not mask a variable value if you want to use variable expansion.
> If both masking and variable expansion are combined, character limitations prevent
> the use of the $ to reference other variables.
