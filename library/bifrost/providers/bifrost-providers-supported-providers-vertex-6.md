---
title: "Vertex AI: 4. AWS Workload Identity Federation (EKS)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: 4. AWS Workload Identity Federation (EKS)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-5.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-7.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: 4. AWS Workload Identity Federation (EKS).

## 4. AWS Workload Identity Federation (EKS)

Set aws_workload_identity to federate the AWS identity attached to the Bifrost workload (EKS IRSA or Pod Identity, ECS task role, EC2 instance profile, or AWS_* env vars) into a GCP token through a Workload Identity Pool AWS provider. No GCP service account key and no static AWS key are required. Bifrost resolves AWS credentials with the AWS SDK default chain, signs an STS GetCallerIdentity request with them, and exchanges that signature at the GCP Security Token Service. The default chain consults static credentials first: if AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are present in the workload environment, Bifrost federates as that key rather than as the attached role, so remove them when the attached role is the intended identity. When service_account_email is set the federated token is swapped for a service-account token; otherwise the federated principal calls Vertex AI directly.

This block takes precedence over auth_credentials and the two must not be combined. The AWS side and the GCP side are set up in AWS Workload Identity Federation below.

## 4. AWS Workload Identity Federation (EKS) (cont. 1)

| Field | Required | Description |
| - | - | - |
| audience | Yes | Provider resource name: //iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/providers/PROVIDER_ID |
| service_account_email | No | Service account to impersonate. Omit to grant Vertex access to the federated principal directly |
| token_lifetime_seconds | No | Lifetime of the impersonated token (600 to 43200, default 3600). Only used with service_account_email. Values above 3600 require the target service account to be allowed by the organization policy constraint constraints/iam.allowServiceAccountCredentialLifetimeExtension; otherwise token generation fails |
| aws_region | No | Region for the STS signature. Defaults to AWS_REGION / AWS_DEFAULT_REGION, then instance metadata |
| aws_role_arn | No | Assume this IAM role with the workload's credentials before the exchange. Usually unnecessary: map the workload's own role in the pool provider |

PROJECT_NUMBER in the audience is the numeric project number, not the project ID you enter elsewhere in the key. Look it up with:

```bash theme={null}
gcloud projects describe PROJECT_ID --format="value(projectNumber)"
```

All string fields accept env.VAR_NAME references. GovCloud and China partitions are supported: the STS host is derived from the region.

> [tab] Web UI
>
> 1. Navigate to "Model Providers" → "Configurations" → "Google Vertex"
> 2. Click "Add Key" (or edit an existing key)
> 3. Under Authentication Method, select "Workload Identity (AWS)"
> 4. Set Project ID: Your Google Cloud project ID
> 5. Set Region: e.g., us-central1
> 6. Set Workload Identity Provider Audience: the //iam.googleapis.com/... resource name of the AWS provider in your pool
> 7. *(Optional)* Set Service Account to Impersonate, AWS Region and AWS Role ARN to Assume
> 8. Save
