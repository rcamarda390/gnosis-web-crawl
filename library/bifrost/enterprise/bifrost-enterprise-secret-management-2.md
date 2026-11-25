---
title: "Secret Management: Setup (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Setup (cont. 2)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management-3.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/enterprise/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Setup (cont. 2).

## Setup (cont. 2)

> | region | No | AWS region (e.g. us-east-1). Falls back to AWS_DEFAULT_REGION or instance metadata if unset. |
> | access_key_id | No | Required when not using IAM roles. Must be set with secret_access_key. |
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

## Setup (cont. 3)

> [tab] GCP Secret Manager
>
> > [tab] Workload Identity (recommended)
> >
> > Bind a GCP service account to your GKE workload or attach one to your Compute Engine instance. No credentials file needed.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     ...
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "gcp-secret-manager",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "gcp": {
> >         "project_id": "my-gcp-project"
> >       }
> >     }
> >   }
> > }
> > ```
>
> > [tab] Service account key
> >
> > Pass the service account key as a JSON string (the full key file contents) or a path to a credentials file on disk. Using an environment variable is recommended.
> >
> > ```json theme={null}
> > {
> >   "config_store": {
> >     ...
> >     "vault_store": {
> >       "enabled": true,
> >       "type": "gcp-secret-manager",
> >       "prefix": "bifrost",
> >       "access_mode": "read_only",
> >       "gcp": {
> >         "project_id": "my-gcp-project",
> >         "credentials_json": "env.GCP_CREDENTIALS_JSON"
> >       }
> >     }
> >   }
> > }
> > ```
>
> #### GCP fields
>
> | Field | Required | Description |
> | - | - | - |
> | project_id | Yes | GCP project containing your secrets. |
> | credentials_json | No | Service account key JSON string or file path. If omitted, Application Default Credentials are used. |
>
> Required IAM role: roles/secretmanager.secretAccessor for read_only. For read_and_write, also grant roles/secretmanager.secretCreator, roles/secretmanager.secretVersionAdder, and roles/secretmanager.secretDeleter.
