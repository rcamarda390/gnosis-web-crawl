---
title: "GitLab Secrets Manager: For GitLab.com"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Secrets Manager: For GitLab.com."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager.md
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager-3.md
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Secrets Manager: For GitLab.com.

## For GitLab.com

#### Enable with GitLab Credits

- Enable with GitLab Credits option [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/254349) in GitLab 19.4.

Prerequisites:

- You must have the Owner role for the top-level group.

To enable GitLab Secrets Manager with GitLab Credits:

1. In the top bar, select Search or go to and find your top-level group.
1. In the left sidebar, select Secure > Secrets manager.
1. Select Enable with GitLab Credits.
1. In the confirmation dialog, select Enable GitLab Secrets Manager.

If your subscription has no GitLab Credits available, the subscription owner must first purchase a monthly commitment
or accept on-demand billing in the Customers Portal.

#### Start a trial

Alternatively, you can [start a 30-day trial](https://docs.gitlab.com/ci/secrets/credit_usage.md#on-gitlabcom) to try GitLab Secrets Manager with temporary evaluation credits.
After the trial expires, GitLab Secrets Manager starts consuming GitLab credits.
To avoid a service interruption, purchase a monthly commitment pool of credits or
accept the usage billing terms before the trial ends.

## For GitLab Self-Managed

Only an administrator can enable or disable the Secrets Manager, and the setting applies to the whole instance.
Until the Secrets Manager is enabled, the Secrets manager item does not appear in the left sidebar.

When you enable GitLab Secrets Manager for the instance, all groups and projects on the instance can use the Secrets Manager.

Prerequisites:

- Administrator access.
- OpenBao must be [installed and configured](https://docs.gitlab.com/administration/secrets_manager/_index.md#install-openbao).
- You must have a Premium or Ultimate subscription.

With an online license, you can start a trial or enable with GitLab Credits.
If your instance uses an offline license, see enable with an offline license.

#### Start a trial

For information about the trial credits, when the trial ends, and the steps to start a trial, see
[start a trial on GitLab Self-Managed](https://docs.gitlab.com/ci/secrets/credit_usage.md#on-gitlab-self-managed).

#### Enable with GitLab Credits

Prerequisites:

- Your instance must have an online cloud license.
- Your subscription must have GitLab Credits available, through a monthly commitment
  or on-demand billing accepted in the Customers Portal.

To enable GitLab Secrets Manager with GitLab Credits:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select Settings > General.
1. Expand GitLab Secrets Manager.
1. Select Enable with GitLab Credits.
1. In the confirmation dialog, select Enable GitLab Secrets Manager.

#### Enable with an offline license

Offline instances cannot start a trial or use Enable with GitLab Credits.
Instead, you turn on the Secrets Manager toggle.

Your offline license must include GitLab Secrets Manager.

To enable GitLab Secrets Manager:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select Settings > General.
1. Expand GitLab Secrets Manager.
1. Turn on the Secrets Manager toggle.

## For GitLab Self-Managed (cont. 1)

If your license does not include GitLab Secrets Manager, the toggle is disabled and the section shows an alert.
Contact the subscription owner to purchase a license.
