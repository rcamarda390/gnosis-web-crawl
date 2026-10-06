---
title: "GitLab Secrets Manager: For a group"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Secrets Manager: For a group."
relates_to: ["gitlab-ci-secrets-secrets-manager", "gitlab-ci-secrets-secrets-manager-3", "gitlab-ci-secrets-secrets-manager-5"]
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Secrets Manager: For a group.

## For a group

{{< history >}}

- Top-level group setting [moved](https://gitlab.com/gitlab-org/gitlab/-/issues/605581) from **Settings** > **General** to **Settings** > **Secure** in GitLab 19.4

{{< /history >}}

Prerequisites:

- You must have the Owner role for the group to manage the secrets permissions.
  Only users with the Owner role for the group can view the defined permissions.
- The Secrets Manager must be enabled for the group.

To update the secrets permissions for a group:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar:
   - In a top-level group, select **Settings** > **Secure**.
   - In a subgroup, select **Settings** > **General** and expand **Permissions and group features**.
1. Under **GitLab Secrets Manager**, in the **User permissions** section:
   - Select **Add** to add permissions rules for specific users or roles.
   - You can set permission scopes to read metadata, read value, write (create & update), and delete secrets.

Users with the Owner role for the group always have permissions to perform all operations in the Secrets Manager.

## Deletion of a project or group

When you [delete a project](../../../user/project/working_with_projects.md#delete-a-project) or [delete a group](../../../user/group/_index.md#schedule-a-group-for-deletion) with secrets:

- The secrets manager for the project or group is disabled and removed from the secrets storage engine.
- All the secrets are permanently deleted.

## Transfer of a project or group

When you [transfer a project](../../../user/project/working_with_projects.md#transfer-a-project) or [transfer a group](../../../user/group/manage.md#transfer-a-group) with secrets:

- The secrets defined for the project or group are not transferred to the project or group in its new namespace.
- The secrets manager for the project or group is disabled and removed from the secrets storage engine.
- All the secrets are permanently deleted.

## Related topics

- [GitLab Secrets Manager credit usage](credit_usage.md)
- [Secret Audit Tool for Variables](https://gitlab.com/guided-explorations/secrets-management/secret-audit-tool-for-variables):
  A community tool that scans a GitLab group hierarchy for CI/CD variables whose names suggest they may hold credentials
  (passwords, tokens, API keys, and similar). It generates an HTML report to help you identify
  variables to migrate to GitLab Secrets Manager.

## Error: `reading from Vault: api error: status code 403`

When a CI/CD pipeline job attempts to fetch a secret, it might return this error:

```plaintext
ERROR: Job failed (system failure): resolving secrets: getting secret: get secret data: reading from Vault: api error: status code 403: 1 error occurred: * permission denied
```

This error happens when a job attempts to fetch a secret that does not exist or has been deleted.

## Error: `inline auth JWT is required`

When a CI/CD pipeline job attempts to fetch a secret, it might return this error:

```plaintext
ERROR: Job failed (system failure): resolving secrets: creating vault client: configuring inline auth: inline auth JWT is required
```

This error happens when the secrets manager instance has not been provisioned yet for the project or the group
that the secret is expected to belong to. The runner cannot configure authentication because no secrets
manager role exists yet.

To resolve this error, enable the Secrets Manager
for your project or group.

Wait for provisioning to complete and create the secret before re-running the pipeline.
