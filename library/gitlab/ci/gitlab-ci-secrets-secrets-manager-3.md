---
title: "GitLab Secrets Manager: Define a secret"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Secrets Manager: Define a secret."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager.md
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager-2.md
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager-4.md
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Secrets Manager: Define a secret.

## Define a secret

You can add secrets to the secrets manager so that it can be used for secure CI/CD pipelines
and workflows.

Secrets defined for a project can only be accessed by pipelines from the same project.
Secrets defined for a group can only be accessed by pipelines in a project directly under the group
or in its subgroup hierarchy.

1. In the top bar, select Search or go to and find your project or group.
1. Select Secure > Secrets manager.
1. Select New secret and fill in the details:
   - Name: Must be unique in the project or group where it's created, 255 characters or fewer, and contain only letters,
     digits, and underscores (_). You cannot change the name after you create the secret.
   - Value: Must be 10 KB (10,000 bytes) or less.
   - Description: Maximum of 200 characters.
   - Environments: Can be:
     - All (default) (*)
     - A specific [environment](by-subject/gitlab/ci/gitlab-ci-environments.md).
     - A [wildcard environment](by-subject/gitlab/ci/gitlab-ci-environments.md).
   - Branches: Option only exists in project settings. Can be:
     - A specific branch.
     - A wildcard branch (must have the * character).
   - Protected Branches: Option only exists in group settings. Optional. Export secrets to pipelines running on protected branches only.
   - Rotation reminder period: Optional. Send an email reminder to rotate the secret after the set number of days.
     Minimum 7 days.
1. Select Add secret.

[By default](https://docs.gitlab.com/administration/instance_limits.md#secrets-manager-limits),
you can store a maximum of 100 secrets per project, and 500 per group. Secrets in a subgroup or
in a member project do not count toward the limit of a parent group.

After you create a secret:

## Define a secret (cont. 1)

- You can use it in the pipeline configuration or in job scripts.
- If you edit the secret, you can only overwrite the value with a new value.
  You cannot retrieve the secret value through the UI. For more information, review the
  [permissions for GitLab Secrets Manager](https://docs.gitlab.com/user/permissions.md#project-secrets-manager).

> [!warning]
> The value of a secret is accessible to all CI/CD pipeline jobs running for the specific environment or branch
> defined when the secret is created or updated. Ensure only users with permission to access
> the value of these secrets can run jobs for the specified environment or branch.

## Use secrets in job scripts

By default, similar to [file type CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md),
a secret is made available in a job as a file with an associated environment variable:

- The secret's key is the environment variable name.
- The secret's value is saved to a temporary file. Unlike masked CI/CD variables, secrets can have spaces and newlines.
- The path to the temporary file is the environment variable value.

Use a secret in job scripts with commands that accept files as inputs, or optionally
directly use the secret as an environment variable.

If a job outputs a secret's value, GitLab replaces the value in the job log with [MASKED].

## For project secrets

Prerequisites:

- GitLab Runner 19.0 or later.

To access secrets stored in the Secret Manager for a project, use the [secrets](by-subject/gitlab/ci/gitlab-ci-yaml.md)
and gitlab_secrets_manager keywords.

For example:

```yaml
job:
  secrets:
    KUBE_CA_PEM:
      gitlab_secrets_manager:
        name: kube_cert
  script:
   - kubectl config set-cluster e2e --server="https://example.com" --certificate-authority="$KUBE_CA_PEM"
```
