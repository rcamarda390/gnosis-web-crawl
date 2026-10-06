---
title: "Secret Management"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Secret Management."
relates_to: ["bifrost-deployment-guides-helm-secret-management-2"]
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Secret Management.

> Configure AWS Secrets Manager, GCP Secret Manager, or HashiCorp Vault in Bifrost Helm deployments

<Note>
  Secret Management is an **enterprise-only** feature. It requires the enterprise Bifrost image and a PostgreSQL config store.
</Note>

Connect an external secret manager so provider keys and other credentials are never stored in Bifrost's database. Configure `vaultStore` under `storage.configStore` in your values file.

Once connected, any secret field in your values file accepts a `vault.<path>` reference in place of a plaintext value or `env.*` reference. See [Secret Management](/enterprise/secret-management) for the full list of supported fields, access modes, and secret rotation.

***

## Configuration

<Tabs group="helm-vault-backend">
  <Tab title="AWS Secrets Manager">
    <Tabs group="helm-aws-auth">
      <Tab title="IAM role (recommended)">
        Attach an IAM role to your pod via IRSA and leave credentials unset - the AWS SDK inherits the role automatically.

        ```yaml theme={null}
        storage:
          configStore:
            vaultStore:
              enabled: true
              type: aws-secrets-manager
              prefix: bifrost
              accessMode: read_only
              aws:
                region: us-east-1
        ```
      </Tab>

      <Tab title="Static credentials">
        ```yaml theme={null}
        storage:
          configStore:
            vaultStore:
              enabled: true
              type: aws-secrets-manager
              prefix: bifrost
              accessMode: read_only
              aws:
                region: us-east-1
                accessKeyId: env.AWS_ACCESS_KEY_ID
                secretAccessKey: env.AWS_SECRET_ACCESS_KEY
        ```

        `accessKeyId` and `secretAccessKey` must be set together.
      </Tab>

      <Tab title="Role assumption">
        Assume a cross-account or restricted IAM role on top of any existing credential source.

        ```yaml theme={null}
        storage:
          configStore:
            vaultStore:
              enabled: true
              type: aws-secrets-manager
              prefix: bifrost
              accessMode: read_only
              aws:
                region: us-east-1
                roleArn: arn:aws:iam::123456789012:role/BifrostSecretsReader
        ```
      </Tab>
    </Tabs>

    #### AWS fields
