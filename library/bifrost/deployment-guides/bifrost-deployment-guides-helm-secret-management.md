---
title: "Secret Management"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-secret-management-2.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/helm/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management.

> Configure AWS Secrets Manager, GCP Secret Manager, HashiCorp Vault, or Azure Key Vault in Bifrost Helm deployments

> [!NOTE]
>
> Secret Management is an enterprise-only feature. It requires the enterprise Bifrost image and a PostgreSQL config store.

Connect an external secret manager so provider keys and other credentials are never stored in Bifrost's database. Configure vaultStore under storage.configStore in your values file.

Once connected, any secret field in your values file accepts a vault.<path> reference in place of a plaintext value or env.* reference. See [Secret Management](by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md) for the full list of supported fields, access modes, and secret rotation.

## Configuration

> [tab] AWS Secrets Manager
>
> > [tab] IAM role (recommended)
> >
> > Attach an IAM role to your pod via IRSA and leave credentials unset - the AWS SDK inherits the role automatically.
> >
> > ```yaml theme={null}
> > storage:
> >   configStore:
> >     vaultStore:
> >       enabled: true
> >       type: aws-secrets-manager
> >       prefix: bifrost
> >       accessMode: read_only
> >       aws:
> >         region: us-east-1
> > ```
>
> > [tab] Static credentials
> >
> > ```yaml theme={null}
> > storage:
> >   configStore:
> >     vaultStore:
> >       enabled: true
> >       type: aws-secrets-manager
> >       prefix: bifrost
> >       accessMode: read_only
> >       aws:
> >         region: us-east-1
> >         accessKeyId: env.AWS_ACCESS_KEY_ID
> >         secretAccessKey: env.AWS_SECRET_ACCESS_KEY
> > ```
> >
> > accessKeyId and secretAccessKey must be set together.
>
> > [tab] Role assumption
> >
> > Assume a cross-account or restricted IAM role on top of any existing credential source.
> >
> > ```yaml theme={null}
> > storage:
> >   configStore:
> >     vaultStore:
> >       enabled: true
> >       type: aws-secrets-manager
> >       prefix: bifrost
> >       accessMode: read_only
> >       aws:
> >         region: us-east-1
> >         roleArn: arn:aws:iam::123456789012:role/BifrostSecretsReader
> > ```
>
> #### AWS fields
>
> | Field | Required | Description |
> | - | - | - |
> | region | No | AWS region (e.g. us-east-1). Falls back to AWS_DEFAULT_REGION or instance metadata if unset. |
> | accessKeyId | No | Required when not using IAM roles. Must be set with secretAccessKey. |
> | secretAccessKey | No | Must be set with accessKeyId. |
> | sessionToken | No | For STS-issued temporary credentials. |
> | roleArn | No | IAM role to assume via STS. |
> | kmsKeyId | No | KMS key for encrypting new secrets (read_and_write only). |

## Configuration (cont. 1)

> [tab] GCP Secret Manager
>
> > [tab] Workload Identity (recommended)
> >
> > Bind a GCP service account to your GKE pod and omit credentials - ADC is used automatically.
> >
> > ```yaml theme={null}
> > storage:
> >   configStore:
> >     vaultStore:
> >       enabled: true
> >       type: gcp-secret-manager
> >       prefix: bifrost
> >       accessMode: read_only
> >       gcp:
> >         projectId: my-gcp-project
> > ```
>
> > [tab] Service account key
> >
> > ```yaml theme={null}
> > storage:
> >   configStore:
> >     vaultStore:
> >       enabled: true
> >       type: gcp-secret-manager
> >       prefix: bifrost
> >       accessMode: read_only
> >       gcp:
> >         projectId: my-gcp-project
> >         credentialsJson: env.GCP_CREDENTIALS_JSON
> > ```
> >
> > credentialsJson accepts a JSON string (the full key file contents) or a file path on disk.
>
> #### GCP fields
>
> | Field | Required | Description |
> | - | - | - |
> | projectId | Yes | GCP project containing your secrets. |
> | credentialsJson | No | Service account key JSON string or file path. If omitted, Application Default Credentials are used. |
