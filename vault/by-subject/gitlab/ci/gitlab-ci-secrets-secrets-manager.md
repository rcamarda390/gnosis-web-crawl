---
title: "GitLab Secrets Manager"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Secrets Manager."
relates_to: ["gitlab-ci-secrets-secrets-manager-2"]
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Secrets Manager.

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/16319) in GitLab 18.3 [with the feature flags](../../../development/feature_flags/_index.md) `secrets_manager` and `ci_tanukey_ui`. Disabled by default.
- Feature flag `ci_tanukey_ui` [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/549940) in GitLab 18.4.
- Made available to some users in a closed beta in GitLab 18.8.
- Group secrets manager [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/17904) and made available to closed beta users in 18.10 [with the feature flag](../../../development/feature_flags/_index.md) `group_secrets_manager`.
- [Changed](https://gitlab.com/groups/gitlab-org/-/work_items/21731) from closed beta to public beta in GitLab 19.0.
- [Changed](https://gitlab.com/groups/gitlab-org/-/work_items/10723) to limited availability on GitLab.com in GitLab 19.3.
- Default read and write permissions for the Maintainer role in projects [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/623437) in GitLab 19.4.
- Default read metadata and create permissions for the Developer role in projects [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/623438) in GitLab 19.5.
- Secrets permissions for groups [removed](https://gitlab.com/gitlab-org/gitlab/-/work_items/623457) in GitLab 19.4. Group permissions no longer grant access, and the `GROUP` principal type, the `groupPath` argument of `PrincipalInput`, and the `group` field of `Principal` were removed from the GraphQL API. Grant permissions to users or roles instead.

{{< /history >}}

## GitLab Secrets Manager (continued 1)

Use GitLab Secrets Manager to encrypt, store, and retrieve credentials securely
for your projects and groups, powered by [OpenBao](https://openbao.org/).
Instead of hardcoding credentials or relying on CI/CD variables,
you can retrieve secrets with [full auditability](../../../user/compliance/audit_event_types.md#secrets-management) using the GitLab access model and audit system.

Secrets represent sensitive information your CI/CD jobs need to function,
such as access tokens, database credentials, or private keys.
Unlike CI/CD variables, which are always available to jobs by default,
secrets must be explicitly requested by a job.

You can [use secrets in CI/CD jobs](#use-secrets-in-job-scripts) or [outside of CI/CD for runtime workloads](non_cicd_access.md), such as Kubernetes, Terraform, or through the API.

GitLab Secrets Manager [consumes GitLab Credits](credit_usage.md).

Share your feedback in [issue 598100](https://gitlab.com/gitlab-org/gitlab/-/work_items/598100).

## Enable GitLab Secrets Manager

When Secrets Manager is enabled for a top-level group, it is also available to all subgroups and projects in that group.

On GitLab Self-Managed, an administrator must first [install and enable GitLab Secrets Manager](../../../administration/secrets_manager/_index.md) for the instance. After Secrets Manager is installed and enabled, you can enable it for specific groups and projects on the instance.

## For GitLab.com

{{< details >}}

Status: Limited Availability

{{< /details >}}

- You can start a 30-day trial to try GitLab Secrets Manager with temporary evaluation credits. After the trial expires, GitLab Secrets Manager starts consuming GitLab credits. To avoid a service interruption, purchase a monthly commitment pool of credits or enable on-demand billing before the trial ends. For more information, see [GitLab Secrets Manager credit usage](credit_usage.md).
- If you opted into the beta before August 21, 2026, your environment has a grace period with continued access until September 21, 2026. After the grace period, GitLab disables access. To continue access, start a trial before the grace period ends.

Prerequisites:

- You must have the Owner role for the top-level group.

1. In the top bar, select **Search or go to** and find your top-level group.
1. In the left sidebar, select **Secure** > **Secrets Manager**.
1. Select **Start 30-day trial**.
