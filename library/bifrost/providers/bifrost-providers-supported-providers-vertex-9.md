---
title: "Vertex AI: Troubleshooting"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: Troubleshooting."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-8.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-10.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: Troubleshooting.

## Troubleshooting

| Symptom | Likely Cause | Fix |
| - | - | - |
| "could not find default credentials" | GKE metadata server not enabled, or Kubernetes ServiceAccount missing WIF annotation | Enable GKE metadata server on the node pool (Step 2); verify the iam.gke.io/gcp-service-account annotation on the ServiceAccount (Step 4) |
| 403 Forbidden from Vertex API | IAM Service Account lacks Vertex permissions | Grant roles/aiplatform.user to the IAM Service Account |
| 403 during token exchange | WIF binding missing | Run the add-iam-policy-binding command from Step 4; confirm roles/iam.workloadIdentityUser is granted |
| Wrong project or region errors | Bifrost config mismatch | Check project_id and region in the Vertex key configuration |

## AWS Workload Identity Federation

When running Bifrost on AWS (EKS, ECS, EC2), [Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation-with-other-clouds) lets the workload's IAM role authenticate to Vertex AI without a GCP service account key. GCP trusts your AWS account through a Workload Identity Pool AWS provider; Bifrost proves the workload's identity with a signed STS GetCallerIdentity request and receives a GCP token in return.

What you need:

1. The GCP-side prerequisites below (APIs enabled, pool and AWS provider, IAM grant)
2. An IAM role attached to the Bifrost workload: an [IRSA](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html) or [EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html) role on EKS, an ECS task role, or an EC2 instance profile. It needs no AWS permissions for this flow; sts:GetCallerIdentity is always allowed. Do not also set AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY in the pod: the SDK default chain prefers static credentials over the attached role, and the exchange would then run as that key.
3. A Bifrost Vertex key using "Workload Identity (AWS)" auth - see AWS Workload Identity Federation (EKS) for Web UI, API, config.json, and Go SDK setup. For Helm, see [Helm - Google Vertex AI](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers.md).

## GCP Prerequisites (AWS)

> [accordion] Step 1: Enable the required APIs
>
> ```bash theme={null}
> gcloud services enable aiplatform.googleapis.com sts.googleapis.com iamcredentials.googleapis.com \
>   --project=PROJECT_ID
> ```
>
> sts.googleapis.com performs the token exchange. iamcredentials.googleapis.com is only used when you impersonate a service account (service_account_email).

> [accordion] Step 2: Create a Workload Identity Pool and an AWS provider
>
> ```bash theme={null}
> # Create the pool
> gcloud iam workload-identity-pools create POOL_ID \
>   --project=PROJECT_ID \
>   --location=global \
>   --display-name="Bifrost on AWS"
>
> # Trust your AWS account. The attribute mapping exposes the assumed role name as attribute.aws_role,
> # and the condition restricts the pool to the Bifrost role only.
> gcloud iam workload-identity-pools providers create-aws PROVIDER_ID \
>   --project=PROJECT_ID \
>   --location=global \
>   --workload-identity-pool=POOL_ID \
>   --account-id=AWS_ACCOUNT_ID \
>   --attribute-mapping="google.subject=assertion.arn,attribute.aws_role=assertion.arn.extract('assumed-role/{role}/')" \
>   --attribute-condition="attribute.aws_role == 'BIFROST_ROLE_NAME'"
> ```
>
> The audience for the Bifrost key is the provider's full resource name:
>
> ```bash theme={null}
> gcloud iam workload-identity-pools providers describe PROVIDER_ID \
>   --project=PROJECT_ID --location=global --workload-identity-pool=POOL_ID \
>   --format="value(name)"
> # //iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/providers/PROVIDER_ID
> ```
>
> Prefix the printed projects/... value with //iam.googleapis.com/ if the command omits it.
