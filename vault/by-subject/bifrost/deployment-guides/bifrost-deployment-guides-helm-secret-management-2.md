---
title: "Secret Management: Configuration (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Secret Management: Configuration (cont. 1)."
relates_to: ["bifrost-deployment-guides-helm-secret-management", "bifrost-deployment-guides-helm-secret-management-3"]
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Secret Management: Configuration (cont. 1).

## Configuration (cont. 1)

    | Field | Required | Description |
    | - | - | - |
    | `region` | No | AWS region (e.g. `us-east-1`). Falls back to `AWS_DEFAULT_REGION` or instance metadata if unset. |
    | `accessKeyId` | No | Required when not using IAM roles. Must be set with `secretAccessKey`. |
    | `secretAccessKey` | No | Must be set with `accessKeyId`. |
    | `sessionToken` | No | For STS-issued temporary credentials. |
    | `roleArn` | No | IAM role to assume via STS. |
    | `kmsKeyId` | No | KMS key for encrypting new secrets (`read_and_write` only). |
  </Tab>

  <Tab title="GCP Secret Manager">
    <Tabs group="helm-gcp-auth">
      <Tab title="Workload Identity (recommended)">
        Bind a GCP service account to your GKE pod and omit credentials - ADC is used automatically.

        ```yaml theme={null}
        storage:
          configStore:
            vaultStore:
              enabled: true
              type: gcp-secret-manager
              prefix: bifrost
              accessMode: read_only
              gcp:
                projectId: my-gcp-project
        ```
      </Tab>

      <Tab title="Service account key">
        ```yaml theme={null}
        storage:
          configStore:
            vaultStore:
              enabled: true
              type: gcp-secret-manager
              prefix: bifrost
              accessMode: read_only
              gcp:
                projectId: my-gcp-project
                credentialsJson: env.GCP_CREDENTIALS_JSON
        ```

        `credentialsJson` accepts a JSON string (the full key file contents) or a file path on disk.
      </Tab>
    </Tabs>

    #### GCP fields

    | Field | Required | Description |
    | - | - | - |
    | `projectId` | Yes | GCP project containing your secrets. |
    | `credentialsJson` | No | Service account key JSON string or file path. If omitted, Application Default Credentials are used. |
  </Tab>

## Configuration (cont. 2)

  <Tab title="HashiCorp Vault">
    Bifrost uses the KV v2 secrets engine. Auth is resolved in order: explicit `token` → AppRole → ambient `VAULT_TOKEN` env var.

    <Tabs group="helm-hcp-auth">
      <Tab title="Token">
        ```yaml theme={null}
        storage:
          configStore:
            vaultStore:
              enabled: true
              type: hashicorp-vault
              prefix: bifrost
              accessMode: read_only
              hashicorp:
                address: https://vault.internal:8200
                token: env.VAULT_TOKEN
        ```
      </Tab>

      <Tab title="AppRole">
        ```yaml theme={null}
        storage:
          configStore:
            vaultStore:
              enabled: true
              type: hashicorp-vault
              prefix: bifrost
              accessMode: read_only
              hashicorp:
                address: https://vault.internal:8200
                mountPath: secret
                roleId: env.VAULT_ROLE_ID
                secretId: env.VAULT_SECRET_ID
        ```
      </Tab>

      <Tab title="Ambient token">
        If `VAULT_TOKEN` is set in the environment and no `token` or AppRole is configured, Bifrost inherits it automatically. Useful with Vault Agent injection.

        ```yaml theme={null}
        storage:
          configStore:
            vaultStore:
              enabled: true
              type: hashicorp-vault
              prefix: bifrost
              accessMode: read_only
              hashicorp:
                address: https://vault.internal:8200
        ```
      </Tab>
    </Tabs>

    #### HashiCorp fields

## Configuration (cont. 3)

    | Field | Required | Description |
    | - | - | - |
    | `address` | No | Vault server URL. Reads `VAULT_ADDR` env var if unset. |
    | `token` | No | Vault token. |
    | `namespace` | No | Vault namespace (HCP Vault / Vault Enterprise). |
    | `mountPath` | No | KV v2 mount path. Defaults to `secret`. |
    | `roleId` | No | AppRole role ID. Must be set together with `secretId`. |
    | `secretId` | No | AppRole secret ID. Must be set together with `roleId`. |
  </Tab>
</Tabs>

***
