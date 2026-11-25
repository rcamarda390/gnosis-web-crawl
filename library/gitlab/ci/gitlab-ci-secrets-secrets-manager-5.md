---
title: "GitLab Secrets Manager: For a group"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Secrets Manager: For a group."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager.md
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager-4.md
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager-6.md
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Secrets Manager: For a group.

## For a group

- Top-level group setting [moved](https://gitlab.com/gitlab-org/gitlab/-/issues/605581) from Settings > General to Settings > Secure in GitLab 19.4
- Write permission [updated](https://gitlab.com/gitlab-org/gitlab/-/work_items/630995) to separate create and update permissions in GitLab 19.6.
- Update permission without create permission [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/270110) in GitLab 19.7.

Prerequisites:

- You must have the Owner role for the group to manage the secrets permissions.
  Only users with the Owner role for the group can view the defined permissions.
- GitLab Secrets Manager must be enabled.

To update the secrets permissions for a group:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar:
   - In a top-level group, select Settings > Secure.
   - In a subgroup, select Settings > General and expand Permissions and group features.
1. Under GitLab Secrets Manager, in the User permissions section:
   - Select Add to add permissions rules for specific users or roles.
   - You can set permission scopes to read metadata, read value, delete, create, and update secrets.
     You can select the update scope without the create scope, so a user can change
     existing secrets but cannot add new ones.
   - Optional. Set an Access expiration date to make the permissions expire.

Users with the Owner role for the group always have permissions to perform all operations in the Secrets Manager.

## Deletion of a project or group

When you [delete a project](by-subject/gitlab/user/gitlab-user-project-working-with-projects.md) or [delete a group](by-subject/gitlab/user/gitlab-user-group.md) with secrets:

- The secrets manager for the project or group is disabled and removed from the secrets storage engine.
- All the secrets are permanently deleted.

## Transfer of a project or group

When you [transfer a project](by-subject/gitlab/user/gitlab-user-project-working-with-projects.md) or [transfer a group](https://docs.gitlab.com/user/group/manage.md#transfer-a-group) with secrets:

- The secrets defined for the project or group are not transferred to the project or group in its new namespace.
- The secrets manager for the project or group is disabled and removed from the secrets storage engine.
- All the secrets are permanently deleted.

## Disable GitLab Secrets Manager

When you disable GitLab Secrets Manager:

- Jobs or workloads that fetch secrets stop working.
- GitLab does not delete your secrets.
- Project and group members can only view details or delete existing secrets.
- The Secrets Manager does not consume GitLab Credits.

If you started a trial, you can enable the Secrets Manager again at any time before the trial ends.

### Disable on GitLab.com

Prerequisites:

- You must have the Owner role for the top-level group.

To disable GitLab Secrets Manager:

1. In the top bar, select Search or go to and find your top-level group.
1. In the left sidebar, select Settings > Secure.
1. In the GitLab Secrets Manager section, turn off the toggle.
1. In the confirmation dialog, select Disable.

To enable the Secrets Manager again, turn the toggle back on.

### Disable on GitLab Self-Managed

Disabling the Secrets Manager applies to all groups and projects on the instance.
With an offline license that includes the add-on, GitLab stops billing for the Secrets Manager.

Prerequisites:

- Administrator access.

To disable GitLab Secrets Manager:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select Settings > General.
1. Expand GitLab Secrets Manager.
1. Turn off the Secrets Manager toggle.
1. In the confirmation dialog, select Disable.
