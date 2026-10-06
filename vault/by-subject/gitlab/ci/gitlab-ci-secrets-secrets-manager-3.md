---
title: "GitLab Secrets Manager: Use secrets in job scripts"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Secrets Manager: Use secrets in job scripts."
relates_to: ["gitlab-ci-secrets-secrets-manager", "gitlab-ci-secrets-secrets-manager-2", "gitlab-ci-secrets-secrets-manager-4"]
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Secrets Manager: Use secrets in job scripts.

## Use secrets in job scripts

By default, similar to [file type CI/CD variables](../../variables/_index.md#use-file-type-cicd-variables),
a secret is made available in a job as a file with an associated environment variable:

- The secret's key is the environment variable name.
- The secret's value is saved to a temporary file. Unlike masked CI/CD variables, secrets can have spaces and newlines.
- The path to the temporary file is the environment variable value.

Use a secret in job scripts with commands that accept files as inputs, or optionally
directly [use the secret as an environment variable](#use-a-secret-as-an-environment-variable-with-file-false).

If a job outputs a secret's value, GitLab replaces the value in the job log with `[MASKED]`.

## For project secrets

Prerequisites:

- GitLab Runner 19.0 or later.

To access secrets stored in the Secret Manager for a project, use the [`secrets`](../../yaml/_index.md#secrets)
and `gitlab_secrets_manager` keywords.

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

## For group secrets

Prerequisites:

- GitLab Runner 19.0 or later.

To access secrets stored in the Secret Manager for a group:

- Use the [`secrets`](../../yaml/_index.md#secrets) and `gitlab_secrets_manager` keywords.
- Specify the group as a secret manager source by using the `source` field with the `group/` prefix followed by the `<full-path-to-group>`.

For example:

```yaml
job:
  secrets:
    KUBE_CA_PEM:
      gitlab_secrets_manager:
        name: kube_cert
        source: group/my-group/my-subgroup
  script:
   - kubectl config set-cluster e2e --server="https://example.com" --certificate-authority="$KUBE_CA_PEM"
```

## Use a secret as an environment variable with `file: false`

To use a secret as an environment variable and not have it stored in a file,
set `file: false` for the secret. For example:

```yaml
job:
  secrets:
    DEPLOY_SECRET:
      gitlab_secrets_manager:
        name: deploy_credentials
      file: false
  script:
    - my_deploy_command --user username --pass $DEPLOY_SECRET
```

In this example, the secret is made available to the job as the `DEPLOY_SECRET` variable,
which you can use like any other environment variable.

## Secret rotation notifications

Users with the Owner role in the project receive an email notification to rotate a secret on the day specified in a secret's configuration.

## Access secrets from non-CI/CD workloads

Workloads that do not run as GitLab CI/CD jobs can read secrets through the Secrets Manager API.
For more information, see [Access secrets from non-CI/CD workloads](non_cicd_access.md).

## For a project

Prerequisites:

- You must have the Owner role for the project to manage the secrets permissions.
- Users with the Maintainer role for the project can view the defined permissions.
- The Secrets Manager must be enabled for the project.

To update the secrets permissions for a project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Visibility, project features, permissions**.
1. Under **GitLab Secrets Manager**, in the **User permissions** section:
   - Select **Add** to add permissions rules for specific users or roles.
   - You can set permission scopes to read metadata, read value, write (create & update), and delete secrets.

For secrets managers enabled in GitLab 19.4 and later, users with the Maintainer role for the project have the
read and write (create & update) permissions by default.

Users with the Developer role for the project have the read metadata and create permissions by default.
The create permission does not include update, so these users can add secrets
but cannot change secrets that already exist.

Users with the Owner role can remove or change these default permissions.
