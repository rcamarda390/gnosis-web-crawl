---
title: "Use external secrets in CI/CD"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Use external secrets in CI/CD."
relates_to:
---

# Use external secrets in CI/CD

> Source: https://docs.gitlab.com/ci/secrets · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Use external secrets in CI/CD.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

CI/CD jobs might need sensitive information, called secrets, to complete work.
This sensitive information could be items like API tokens, database credentials, or private keys.
Secrets are sourced from a secrets provider.

Unlike CI/CD variables which are always available in jobs, secrets must be explicitly
requested by a job.

GitLab supports several secret management providers, including:

1. [HashiCorp Vault](https://docs.gitlab.com/ci/hashicorp_vault.md)
1. [Google Cloud Secret Manager](https://docs.gitlab.com/ci/gcp_secret_manager.md)
1. [Azure Key Vault](https://docs.gitlab.com/ci/azure_key_vault.md)
1. [AWS Secrets Manager](https://docs.gitlab.com/ci/aws_secrets_manager.md)

These integrations use [ID tokens](https://docs.gitlab.com/ci/id_token_authentication.md) for authentication.
You can also use ID tokens to manually authenticate with any secrets provider that supports
OIDC authentication with JSON web tokens (JWT).
