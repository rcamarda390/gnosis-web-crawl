---
title: "GitLab Secrets Manager: For GitLab Self-Managed"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Secrets Manager: For GitLab Self-Managed."
relates_to: ["gitlab-ci-secrets-secrets-manager", "gitlab-ci-secrets-secrets-manager-3"]
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Secrets Manager: For GitLab Self-Managed.

## For GitLab Self-Managed

{{< details >}}

- Status: Beta

{{< /details >}}

> [!note]
> GitLab Secrets Manager is free during public beta. GitLab notifies you before general availability, so that you have time to start a trial or opt into on-demand billing for GitLab Credits.

#### For a project

Prerequisites:

- You must have the Owner role for the project.

To enable or disable GitLab Secrets Manager for a project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Visibility, project features, permissions**.
1. Turn on the **GitLab Secrets Manager** toggle and wait for the secrets manager to be provisioned.

   > [!warning]
   > If you later disable the Secrets Manager for the project, all the project secrets are permanently deleted.
   > These secrets cannot be recovered.

Secrets defined for a project can only be accessed by pipelines from the same project.

#### For a group

{{< history >}}

- Top-level group setting [moved](https://gitlab.com/gitlab-org/gitlab/-/issues/605581) from **Settings** > **General** to **Settings** > **Secure** in GitLab 19.4

{{< /history >}}

Prerequisites:

- You must have the Owner role for the group.

To enable or disable GitLab Secrets Manager for a group:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar:
   - In a top-level group, select **Settings** > **Secure**.
   - In a subgroup, select **Settings** > **General** and expand **Permissions and group features**.
1. Turn on the **GitLab Secrets Manager** toggle and wait for the secrets manager to be provisioned.

   > [!warning]
   > If you later disable the Secrets Manager for the group, all the group secrets are permanently deleted.
   > These secrets cannot be recovered.

Secrets defined for a group can only be accessed by pipelines in a project directly under the group or in its subgroup hierarchy.

## Define a secret

You can add secrets to the secrets manager so that it can be used for secure CI/CD pipelines
and workflows.

1. In the top bar, select **Search or go to** and find your project or group.
1. Select **Secure** > **Secrets manager**.
1. Select **Add secret** and fill in the details:
   - **Name**: Must be unique in the project.
   - **Value**: Must be 10 KB (10,000 bytes) or less.
   - **Description**: Maximum of 200 characters.
   - **Environments**: Can be:
     - **All (default)** (`*`)
     - A specific [environment](../../environments/_index.md#types-of-environments).
     - A [wildcard environment](../../environments/_index.md#limit-the-environment-scope-of-a-cicd-variable).
   - **Branch**: Option only exists in project settings. Can be:
     - A specific branch.
     - A wildcard branch (must have the `*` character).
   - **Protected**: Option only exists in group settings. Optional. Export secrets to pipelines running on protected branches only.
   - **Rotation reminder**: Optional. Send an email reminder to rotate the secret after the set number of days.
     Minimum 7 days.

[By default](../../../administration/instance_limits.md#secrets-manager-limits),
you can store a maximum of 100 secrets per project, and 500 per group. Secrets in a subgroup or
in a member project do not count toward the limit of a parent group.

After you create a secret:

- You can use it in the pipeline configuration or in job scripts.
- If you edit the secret, you can only overwrite the value with a new value.
  You cannot retrieve the secret value through the UI. For more information, review the
  [permissions for GitLab Secrets Manager](../../../user/permissions.md#project-secrets-manager).

## Define a secret (cont. 1)

> [!warning]
> The value of a secret is accessible to all CI/CD pipeline jobs running for the specific environment or branch
> defined when the secret is created or updated. Ensure only users with permission to access
> the value of these secrets can run jobs for the specified environment or branch.
