---
title: "Secret Management"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-secret-management-2.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management.

> Configure AWS Secrets Manager, GCP Secret Manager, HashiCorp Vault, or Azure Key Vault in config.json using config_store.vault_store

> [!NOTE]
>
> Secret Management is an enterprise-only feature and requires the enterprise Bifrost image and a PostgreSQL config store.

Connect an external secret manager so provider keys and other credentials are never stored in Bifrost's database. Configure vault_store under config_store in config.json.

Once connected, any secret field in config.json accepts a vault.<path> reference in place of a plaintext value or env.* reference. See [Secret Management](by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md) for the full list of supported fields, access modes, and secret rotation.

## Configuration

> [tab] AWS Secrets Manager
>
> > [tab] IAM role (recommended)
> >
> > Attach an IAM role to your instance, ECS task, or EKS pod. No credentials needed in config - the AWS SDK inherits the role automatically.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >    ...
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "aws-secrets-manager",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "aws": {
> >         "region": "us-east-1"
> >       }
> >     }
> >   }
> > }
> > ```
> >
> > For EKS with IRSA, annotate your service account with the role ARN and leave credentials unset.
>
> > [tab] Static credentials
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "aws-secrets-manager",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "aws": {
> >         "region": "us-east-1",
> >         "access_key_id": "env.AWS_ACCESS_KEY_ID",
> >         "secret_access_key": "env.AWS_SECRET_ACCESS_KEY"
> >       }
> >     }
> >   }
> > }
> > ```
> >
> > access_key_id and secret_access_key must be set together.
>
> > [tab] Role assumption
> >
> > Assume a cross-account or restricted IAM role on top of any existing credential source.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "aws-secrets-manager",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "aws": {
> >         "region": "us-east-1",
> >         "role_arn": "arn:aws:iam::123456789012:role/BifrostSecretsReader"
> >       }
> >     }
> >   }
> > }
> > ```
>
> #### AWS fields
>
> | Field | Required | Description |
> | - | - | - |
> | region | No | AWS region (e.g. us-east-1). Falls back to AWS_DEFAULT_REGION or instance metadata if unset. |
> | access_key_id | No | Required when not using IAM roles. Must be set with secret_access_key. |

## Configuration (cont. 1)

> | secret_access_key | No | Must be set with access_key_id. |
> | session_token | No | For STS-issued temporary credentials. |
> | role_arn | No | IAM role to assume via STS. |
> | kms_key_id | No | KMS key for encrypting new secrets (read_and_write only). |
>
> Minimum IAM policy for read_only:
>
> ```json theme={null}
> {
>   "Version": "2012-10-17",
>   "Statement": [
>     {
>       "Effect": "Allow",
>       "Action": "secretsmanager:GetSecretValue",
>       "Resource": "arn:aws:secretsmanager:us-east-1:*:secret:bifrost/*"
>     },
>     {
>       "Effect": "Allow",
>       "Action": "secretsmanager:ListSecrets",
>       "Resource": "*"
>     }
>   ]
> }
> ```
>
> Add secretsmanager:CreateSecret, secretsmanager:PutSecretValue, and secretsmanager:DeleteSecret for read_and_write.
