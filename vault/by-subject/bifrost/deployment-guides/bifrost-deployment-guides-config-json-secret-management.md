---
title: "Secret Management"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Secret Management."
relates_to: ["bifrost-deployment-guides-config-json-secret-management-2"]
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Secret Management.

> Configure AWS Secrets Manager, GCP Secret Manager, or HashiCorp Vault in config.json using config_store.vault_store

<Note>
  Secret Management is an **enterprise-only** feature and requires the enterprise Bifrost image and a PostgreSQL config store.
</Note>

Connect an external secret manager so provider keys and other credentials are never stored in Bifrost's database. Configure `vault_store` under `config_store` in `config.json`.

Once connected, any secret field in `config.json` accepts a `vault.<path>` reference in place of a plaintext value or `env.*` reference. See [Secret Management](/enterprise/secret-management) for the full list of supported fields, access modes, and secret rotation.

***

## Configuration

<Tabs group="cj-vault-backend">
  <Tab title="AWS Secrets Manager">
    <Tabs group="cj-aws-auth">
      <Tab title="IAM role (recommended)">
        Attach an IAM role to your instance, ECS task, or EKS pod. No credentials needed in config - the AWS SDK inherits the role automatically.

        ```json theme={null}
        {
          "config_store": {
           ...
            "vault_store": {
              "enabled": true,
              "type": "aws-secrets-manager",
              "prefix": "bifrost",
              "access_mode": "read_only",
              "aws": {
                "region": "us-east-1"
              }
            }
          }
        }
        ```

        For EKS with IRSA, annotate your service account with the role ARN and leave credentials unset.
      </Tab>

      <Tab title="Static credentials">
        ```json theme={null}
        {
          "config_store": {
            "vault_store": {
              "enabled": true,
              "type": "aws-secrets-manager",
              "prefix": "bifrost",
              "access_mode": "read_only",
              "aws": {
                "region": "us-east-1",
                "access_key_id": "env.AWS_ACCESS_KEY_ID",
                "secret_access_key": "env.AWS_SECRET_ACCESS_KEY"
              }
            }
          }
        }
        ```

        `access_key_id` and `secret_access_key` must be set together.
      </Tab>

      <Tab title="Role assumption">
        Assume a cross-account or restricted IAM role on top of any existing credential source.
