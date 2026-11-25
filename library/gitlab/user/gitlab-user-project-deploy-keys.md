---
title: "Deploy keys"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/deploy_keys
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Deploy keys."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-deploy-keys-2.md
---

# Deploy keys

> Source: https://docs.gitlab.com/user/project/deploy_keys · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy keys.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Use deploy keys to access repositories that are hosted in GitLab. In most cases, you use deploy keys
to access a repository from an external host, like a build server or Continuous Integration (CI) server.

Depending on your needs, you might want to use a [deploy token](by-subject/gitlab/user/gitlab-user-project-deploy-tokens.md) to access a repository instead.

| Attribute        |  Deploy key | Deploy token |
|------------------|-------------|--------------|
| Sharing          | Shareable between multiple projects, even those in different groups. | Belong to a project or group. |
| Source           | Public SSH key generated on an external host. | Generated on your GitLab instance, and is provided to users only at creation time. |
| Accessible resources  | Git repository over SSH | Git repository over HTTP, package registry, and container registry. |

Deploy keys can't be used for Git operations if [external authorization](https://docs.gitlab.com/administration/settings/external_authorization.md) is enabled.

## Scope

A deploy key has a defined scope when it is created:

- Project deploy key: Access is limited to the selected project.
- Public deploy key: Access can be granted to any project in a GitLab instance. Access to each
  project must be granted by a user with at least
  the Maintainer role.

You cannot change a deploy key's scope after creating it.

## Permissions

A deploy key is given a permission level when it is created:

- Read-only: A read-only deploy key can only read from the repository.
- Read-write: A read-write deploy key can read from, and write to, the repository.

A deploy key can also read from the project's [wiki](by-subject/gitlab/user/gitlab-user-project-wiki.md) repository. This includes
wikis with visibility set to.
A deploy key cannot read from a disabled wiki.

You can change a deploy key's permission level after creating it. Changing a project deploy key's
permissions only applies for the current project.

If a push that uses a deploy key triggers additional processes, the creator of the key must be authorized. For example:

- When a deploy key is used to push a commit to a [protected branch](https://docs.gitlab.com/user/repository/branches/protected.md),
  the creator of the deploy key must have access to the branch.
- When a deploy key is used to push a commit that triggers a CI/CD pipeline, the creator of the
  deploy key must have access to the CI/CD resources, including protected environments and secret
  variables.

## Security implications

Deploy keys are meant to facilitate non-human interaction with GitLab. For example, you can use a deploy key
to grant permissions to a script that automatically runs on a server in your organization.

You should use [a service account](https://docs.gitlab.com/profile/service_accounts.md), and create the deploy key with the service account.
If you use another user account to create deploy keys, that user is granted privileges that persist until the deploy key is revoked.

In addition:

- If the deploy key owner is blocked, the deploy key is
  rejected. It cannot be used for any repository operations,
  including pulls and pushes.
- Deploy keys are not rejected when the deploy key owner is removed from the group or project.
  The deploy key continues to provide access until it is revoked.
- When a deploy key is specified in a protected branch rule, the creator of the deploy key:
  - Gains access to the protected branch, and to the deploy key itself.
  - Can push to the protected branch, if the deploy key has read-write permission.
    This is true even if the branch is protected against changes from all users.

As with all sensitive information, you should ensure only those who need access to the secret can read it.
For human interactions, use credentials tied to users such as personal access tokens.

To help detect a potential secret leak, you can use the
[audit event](https://docs.gitlab.com/compliance/audit_event_schema.md#git-operation-fields) feature.
