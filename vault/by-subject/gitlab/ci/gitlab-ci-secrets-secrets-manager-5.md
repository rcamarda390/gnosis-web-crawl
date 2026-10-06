---
title: "GitLab Secrets Manager: Error: `namespace does not have access to GitLab Secrets Manager`"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Secrets Manager: Error: `namespace does not have access to GitLab Secrets Manager`."
relates_to: ["gitlab-ci-secrets-secrets-manager", "gitlab-ci-secrets-secrets-manager-4"]
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Secrets Manager: Error: `namespace does not have access to GitLab Secrets Manager`.

## Error: `namespace does not have access to GitLab Secrets Manager`

Jobs that request secrets from GitLab Secrets Manager fail with this error before a runner
picks them up when the namespace does not have access to GitLab Secrets Manager.

#### GitLab.com

Possible causes on GitLab.com:

- The trial has expired.
- The group has no GitLab credits available.
- On-demand billing is turned off.
- The subscription grace period has expired.
- The open beta has ended and the namespace did not opt in.

To restore access for the top-level group, start a free trial or enable on-demand
billing for the Secrets Manager. If the subscription has lapsed, renew it. For more
information, see [GitLab Secrets Manager usage and billing](secrets_manager_billing.md).

#### GitLab Self-Managed

On GitLab Self-Managed, GitLab resolves access to Secrets Manager at the instance
level, not per group.

Possible causes:

- The instance is using a trial license. Secrets Manager trials are only available with a paid subscription.
- The Secrets Manager trial has expired.
- The instance subscription does not include GitLab Secrets Manager.
- The subscription grace period has expired.
- For offline licenses, the license does not include an active GitLab Secrets Manager add-on.

To restore access, ask an instance administrator to add GitLab Secrets Manager to the
instance subscription. Instances with a paid subscription can also start a free trial.
