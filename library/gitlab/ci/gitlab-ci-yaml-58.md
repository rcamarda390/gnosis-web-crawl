---
title: "CI/CD YAML syntax reference: secrets (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: secrets (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-57.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-59.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: secrets (cont. 1).

## secrets (cont. 1)

Use secrets:gcp_secret_manager to specify secrets provided by [GCP Secret Manager](https://cloud.google.com/security/products/secret-manager).

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- name: Name of the secret.
- version: Version of the secret.

Example of secrets:gcp_secret_manager:

```yaml
job:
  secrets:
    DATABASE_PASSWORD:
      gcp_secret_manager:
        name: 'test'
        version: 2
```

Related topics:

- [Use GCP Secret Manager secrets in GitLab CI/CD](https://docs.gitlab.com/secrets/gcp_secret_manager.md).

#### secrets:gitlab_secrets_manager

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/21731) in GitLab 19.0. Requires GitLab Runner 19.0 or later.

Use secrets:gitlab_secrets_manager to specify secrets from the [GitLab Secrets Manager](by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager.md).

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- name: Name of the secret.
- source: Optional. Source of the secret. Defaults to the current project when not specified. For a group secret, use group/<full-path-to-group>. The group must be the project's group or one of its parent groups.

Example of secrets:gitlab_secrets_manager:

```yaml
job:
  secrets:
    MY_DEPLOY_SECRET:
      gitlab_secrets_manager:
        name: deployment_token
```

#### secrets:azure_key_vault

Use secrets:azure_key_vault to specify secrets provided by a [Azure Key Vault](https://azure.microsoft.com/en-us/products/key-vault/).

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- name: Name of the secret.
- version: Version of the secret.

Example of secrets:azure_key_vault:

```yaml
job:
  secrets:
    DATABASE_PASSWORD:
      azure_key_vault:
        name: 'test'
        version: 'test'
```

Related topics:

- [Use Azure Key Vault secrets in GitLab CI/CD](https://docs.gitlab.com/secrets/azure_key_vault.md).

#### secrets:file

## secrets (cont. 2)

Use secrets:file to configure the secret to be stored as either a
[file or variable type CI/CD variable](by-subject/gitlab/ci/gitlab-ci-variables.md)

By default, the secret is passed to the job as a file type CI/CD variable. The value
of the secret is stored in the file and the variable contains the path to the file.

If your software can't use file type CI/CD variables, set file: false to store
the secret value directly in the variable.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- true (default) or false.

Example of secrets:file:

```yaml
job:
  secrets:
    DATABASE_PASSWORD:
      vault: production/db/password@ops
      file: false
```

Additional details:

- The file keyword is a setting for the CI/CD variable and must be nested under
  the CI/CD variable name, not in the vault section.

#### secrets:token

Use secrets:token to explicitly select a token to use when authenticating with the external secrets provider by referencing the token's CI/CD variable.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- The name of an ID token

Example of secrets:token:

```yaml
job:
  id_tokens:
    AWS_TOKEN:
      aud: https://aws.example.com
    VAULT_TOKEN:
      aud: https://vault.example.com
  secrets:
    DB_PASSWORD:
      vault: gitlab/production/db
      token: $VAULT_TOKEN
```

Additional details:

- When the token keyword is not set and there is only one token defined, the defined token is automatically used.
- If there is more than one token defined, you should specify which token to use by setting the token keyword.
  If you do not specify which token to use, it is not possible to predict which token is used each time the job runs.
