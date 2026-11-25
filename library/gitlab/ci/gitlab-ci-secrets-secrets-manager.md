---
title: "GitLab Secrets Manager"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Secrets Manager."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager-2.md
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Secrets Manager.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/16319) in GitLab 18.3 [with the feature flags](https://docs.gitlab.com/development/feature_flags/_index.md) secrets_manager and ci_tanukey_ui. Disabled by default.
- Feature flag ci_tanukey_ui [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/549940) in GitLab 18.4.
- Made available to some users in a closed beta in GitLab 18.8.
- Group secrets manager [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/17904) and made available to closed beta users in 18.10 [with the feature flag](https://docs.gitlab.com/development/feature_flags/_index.md) group_secrets_manager.
- [Changed](https://gitlab.com/groups/gitlab-org/-/work_items/21731) from closed beta to public beta in GitLab 19.0.
- [Changed](https://gitlab.com/groups/gitlab-org/-/work_items/10723) to limited availability on GitLab.com in GitLab 19.3.
- Default read and write permissions for the Maintainer role in projects [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/623437) in GitLab 19.4.
- Default read metadata and create permissions for the Developer role in projects [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/623438) in GitLab 19.5.
- Secrets permissions for groups [removed](https://gitlab.com/gitlab-org/gitlab/-/work_items/623457) in GitLab 19.4. Group permissions no longer grant access, and the GROUP principal type, the groupPath argument of PrincipalInput, and the group field of Principal were removed from the GraphQL API. Grant permissions to users or roles instead.
- Feature flags secrets_manager and group_secrets_manager [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/259222) in GitLab 19.5.
- [Generally available](https://gitlab.com/groups/gitlab-org/-/work_items/17903) in GitLab 19.5.

## GitLab Secrets Manager (continued 1)

Use GitLab Secrets Manager to encrypt, store, and retrieve credentials securely
for your projects and groups, powered by [OpenBao](https://openbao.org/).
Instead of hardcoding credentials or relying on CI/CD variables,
you can retrieve secrets with [full auditability](https://docs.gitlab.com/user/compliance/audit_event_types.md#secrets-management) using the GitLab access model and audit system.

Secrets represent sensitive information your CI/CD jobs need to function,
such as access tokens, database credentials, or private keys.
Unlike CI/CD variables, which are always available to jobs by default,
secrets must be explicitly requested by a job.

You can use secrets in CI/CD jobs or [with external tools](https://docs.gitlab.com/ci/secrets/external-tools.md) like Kubernetes and Terraform.

GitLab Secrets Manager [consumes GitLab Credits](https://docs.gitlab.com/ci/secrets/credit_usage.md).

Share your feedback in [issue 598100](https://gitlab.com/gitlab-org/gitlab/-/work_items/598100).

## Enable GitLab Secrets Manager

On GitLab.com, you enable GitLab Secrets Manager for a top-level group.
All subgroups and projects in that group can then use the Secrets Manager.

On GitLab Self-Managed, an administrator enables the Secrets Manager for the instance.
All groups and projects on the instance can then use the Secrets Manager.

After the Secrets Manager is enabled, you can create secrets in any of those groups and projects.
