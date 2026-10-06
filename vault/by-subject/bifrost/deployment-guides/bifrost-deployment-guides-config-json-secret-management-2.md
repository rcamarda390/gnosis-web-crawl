---
title: "Secret Management: Configuration (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Secret Management: Configuration (cont. 1)."
relates_to: ["bifrost-deployment-guides-config-json-secret-management", "bifrost-deployment-guides-config-json-secret-management-3"]
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Secret Management: Configuration (cont. 1).

## Configuration (cont. 1)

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
                "role_arn": "arn:aws:iam::123456789012:role/BifrostSecretsReader"
              }
            }
          }
        }
        ```
      </Tab>
    </Tabs>

    #### AWS fields

    | Field | Required | Description |
    | - | - | - |
    | `region` | No | AWS region (e.g. `us-east-1`). Falls back to `AWS_DEFAULT_REGION` or instance metadata if unset. |
    | `access_key_id` | No | Required when not using IAM roles. Must be set with `secret_access_key`. |
    | `secret_access_key` | No | Must be set with `access_key_id`. |
    | `session_token` | No | For STS-issued temporary credentials. |
    | `role_arn` | No | IAM role to assume via STS. |
    | `kms_key_id` | No | KMS key for encrypting new secrets (`read_and_write` only). |

    **Minimum IAM policy** for `read_only`:

    ```json theme={null}
    {
      "Version": "2012-10-17",
      "Statement": [
        {
          "Effect": "Allow",
          "Action": "secretsmanager:GetSecretValue",
          "Resource": "arn:aws:secretsmanager:us-east-1:*:secret:bifrost/*"
        },
        {
          "Effect": "Allow",
          "Action": "secretsmanager:ListSecrets",
          "Resource": "*"
        }
      ]
    }
    ```

    Add `secretsmanager:CreateSecret`, `secretsmanager:PutSecretValue`, and `secretsmanager:DeleteSecret` for `read_and_write`.
  </Tab>

  <Tab title="GCP Secret Manager">
    <Tabs group="cj-gcp-auth">
      <Tab title="Workload Identity (recommended)">
        Bind a GCP service account to your GKE pod or Compute Engine instance and omit credentials - Application Default Credentials are used automatically.

## Configuration (cont. 2)

        ```json theme={null}
        {
          "config_store": {
            "vault_store": {
              "enabled": true,
              "type": "gcp-secret-manager",
              "prefix": "bifrost",
              "access_mode": "read_only",
              "gcp": {
                "project_id": "my-gcp-project"
              }
            }
          }
        }
        ```
      </Tab>

      <Tab title="Service account key">
        ```json theme={null}
        {
          "config_store": {
            "vault_store": {
              "enabled": true,
              "type": "gcp-secret-manager",
              "prefix": "bifrost",
              "access_mode": "read_only",
              "gcp": {
                "project_id": "my-gcp-project",
                "credentials_json": "env.GCP_CREDENTIALS_JSON"
              }
            }
          }
        }
        ```

        `credentials_json` accepts a JSON string (the full key file contents) or a file path on disk.
      </Tab>
    </Tabs>

    #### GCP fields

    | Field | Required | Description |
    | - | - | - |
    | `project_id` | Yes | GCP project containing your secrets. |
    | `credentials_json` | No | Service account key JSON string or file path. If omitted, Application Default Credentials are used. |

    **Required IAM role:** `roles/secretmanager.secretAccessor` for `read_only`. For `read_and_write`, also grant `roles/secretmanager.secretCreator`, `roles/secretmanager.secretVersionAdder`, and `roles/secretmanager.secretDeleter`.
  </Tab>

  <Tab title="HashiCorp Vault">
    Bifrost uses the KV v2 secrets engine. Auth is resolved in order: explicit `token` → AppRole → ambient `VAULT_TOKEN` env var.
