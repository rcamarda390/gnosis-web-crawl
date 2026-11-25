---
title: "Pipeline security"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipeline_security
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Pipeline security."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-pipeline-security-2.md
---

# Pipeline security

> Source: https://docs.gitlab.com/ci/pipeline_security · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pipeline security.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

## Secrets Management

Secrets management is the system that developers use to securely store sensitive data
in a secure environment with strict access controls. A secret is a sensitive credential
that should be kept confidential. Examples of a secret include:

- Passwords
- SSH keys
- Access tokens
- Any other types of credentials where exposure would be harmful to an organization

## Secrets storage

### Secrets management providers

Secrets that are the most sensitive and under the strictest policies should be stored
in a secrets manager. When using a secrets manager solution, secrets are stored outside
of the GitLab instance. Several providers offer this service, including
[HashiCorp Vault](https://www.vaultproject.io), [Azure Key Vault](https://azure.microsoft.com/en-us/products/key-vault),
and [Google Cloud Secret Manager](https://cloud.google.com/security/products/secret-manager).

You can use the GitLab native integrations for certain [external secret management providers](by-subject/gitlab/ci/gitlab-ci-secrets.md) to retrieve those secrets in CI/CD pipelines when they are needed.

### CI/CD variables

[CI/CD Variables](by-subject/gitlab/ci/gitlab-ci-variables.md) are a convenient way to store and reuse data
in a CI/CD pipeline, but variables are less secure than secrets management providers.
Variable values:

- Are stored in the GitLab project, group, or instance settings. Users with access
  to the settings have access to variable values that are not [hidden](by-subject/gitlab/ci/gitlab-ci-variables.md).
- Can be [overridden](by-subject/gitlab/ci/gitlab-ci-variables.md),
  making it hard to determine which value was used.
- Can be exposed by accidental pipeline misconfiguration.

Information suitable for storage in a variable should be data that can be exposed without risk of exploitation (non-sensitive).

Sensitive data should be stored in a secrets management solution. If you don't have
a secrets management solution and want to store sensitive data in a CI/CD variable, be sure to always:

- [Mask the variables](by-subject/gitlab/ci/gitlab-ci-variables.md).
- [Hide the variables](by-subject/gitlab/ci/gitlab-ci-variables.md).
- [Protect the variables](by-subject/gitlab/ci/gitlab-ci-variables.md) when possible.

## Pass parameters to CI/CD pipelines

For passing parameters to CI/CD pipelines, use [CI/CD inputs](by-subject/gitlab/ci/gitlab-ci-inputs.md)
instead of pipeline variables.

Inputs provide:

- Type-safe validation at pipeline creation.
- Explicit parameter contracts.
- Scoped availability that enhances security.

Consider [disabling pipeline variables](by-subject/gitlab/ci/gitlab-ci-variables.md)
when implementing inputs to prevent security vulnerabilities, because pipeline variables:

- Lack type validation.
- Can override predefined variables causing unexpected behavior.
- Share the same permission scope as sensitive secrets.

## Pipeline Integrity

The key security principles of ensuring pipeline integrity include:

- Supply Chain Security: Assets should be obtained from trusted sources and their integrity verified.
- Reproducibility: Pipelines should produce consistent results when using the same inputs.
- Auditability: All pipeline dependencies should be traceable and their provenance verifiable.
- Version Control: Changes to pipeline dependencies should be tracked and controlled.
