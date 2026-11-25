---
title: "GitLab Secrets Manager: Related topics"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Secrets Manager: Related topics."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager.md
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager-5.md
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager-7.md
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Secrets Manager: Related topics.

## Related topics

- [GitLab Secrets Manager credit usage](https://docs.gitlab.com/ci/secrets/credit_usage.md)
- [Rotate leaked tokens with GitLab Duo](https://docs.gitlab.com/ci/secrets/rotate-leaked-tokens.md)
- [Secret Audit Tool for Variables](https://gitlab.com/guided-explorations/secrets-management/secret-audit-tool-for-variables):
  A community tool that scans a GitLab group hierarchy for CI/CD variables whose names suggest they may hold credentials
  (passwords, tokens, API keys, and similar). It generates an HTML report to help you identify
  variables to migrate to GitLab Secrets Manager.

## Error: reading from Vault: api error: status code 403

When a CI/CD pipeline job attempts to fetch a secret, it might return this error:

```plaintext
ERROR: Job failed: resolving secrets: resolving secret "DB_PASSWORD": getting secret: get secret data: reading from Vault: api error: status code 403: 1 error occurred: * permission denied
```

The error names the CI/CD variable of the secret that the job could not read.
Possible causes:

- The secret does not exist or was deleted.
- The secret's Environments setting does not include the job's environment.
  A job without an environment can read only secrets available to all environments.
- The secret's Branches or Protected Branches setting does not include the job's branch.

## Error: inline auth JWT is required

When a CI/CD pipeline job attempts to fetch a secret, it might return this error:

```plaintext
ERROR: Job failed (system failure): resolving secrets: resolving secret "DB_PASSWORD": creating vault client: configuring inline auth: inline auth JWT is required
```

This error happens when the secrets manager instance has not been provisioned yet for the project or the group
that the secret is expected to belong to. The runner cannot configure authentication because no secrets
manager role exists yet.

To resolve this error, create a secret in the project or group.
Then re-run the pipeline.

## Error: namespace does not have access to GitLab Secrets Manager

Jobs that request secrets from GitLab Secrets Manager fail with this error before a runner
picks them up when the namespace does not have access to GitLab Secrets Manager.

#### GitLab.com

Possible causes on GitLab.com:

- The trial has expired.
- The group has no GitLab credits available.
- On-demand billing is turned off.
- The subscription grace period has expired.
- The open beta has ended and the namespace did not opt in.

To restore access for the top-level group, start a free trial or
enable GitLab Secrets Manager with GitLab Credits.
The subscription must have GitLab Credits available through a monthly commitment
or on-demand billing. If the subscription has lapsed, renew it. For more
information, see [GitLab Secrets Manager usage and billing](https://docs.gitlab.com/ci/secrets/secrets_manager_billing.md).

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
