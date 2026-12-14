---
title: "Vertex AI: GCP Prerequisites (AWS) (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: GCP Prerequisites (AWS) (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-9.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-11.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: GCP Prerequisites (AWS) (cont. 1).

## GCP Prerequisites (AWS) (cont. 1)

> [accordion] Step 3: Grant Vertex AI access
>
> Pick one of the two models. The principal in both is the pool-scoped identity of your AWS role:
>
> ```
> principalSet://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/attribute.aws_role/BIFROST_ROLE_NAME
> ```
>
> Option A - direct access (no service account). Leave service_account_email empty in the Bifrost key and grant the role directly:
>
> ```bash theme={null}
> gcloud projects add-iam-policy-binding PROJECT_ID \
>   --member="principalSet://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/attribute.aws_role/BIFROST_ROLE_NAME" \
>   --role="roles/aiplatform.user"
> ```
>
> Option B - impersonate a service account. Set service_account_email in the Bifrost key, give the service account Vertex access, and let the federated principal impersonate it:
>
> ```bash theme={null}
> gcloud iam service-accounts create IAM_SA_NAME \
>   --display-name="Bifrost Vertex AI" --project=PROJECT_ID
>
> gcloud projects add-iam-policy-binding PROJECT_ID \
>   --member="serviceAccount:IAM_SA_NAME@PROJECT_ID.iam.gserviceaccount.com" \
>   --role="roles/aiplatform.user"
>
> gcloud iam service-accounts add-iam-policy-binding \
>   IAM_SA_NAME@PROJECT_ID.iam.gserviceaccount.com \
>   --role="roles/iam.workloadIdentityUser" \
>   --member="principalSet://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/attribute.aws_role/BIFROST_ROLE_NAME"
> ```

## GCP Prerequisites (AWS) (cont. 2)

> [accordion] Step 4: Attach the IAM role to the Bifrost workload (EKS)
>
> With IRSA, annotate the Kubernetes ServiceAccount and let the EKS webhook inject the web identity token:
>
> ```bash theme={null}
> kubectl annotate serviceaccount KSA_NAME \
>   --namespace NAMESPACE \
>   eks.amazonaws.com/role-arn=arn:aws:iam::AWS_ACCOUNT_ID:role/BIFROST_ROLE_NAME
> ```
>
> With EKS Pod Identity, two prerequisites come first. The cluster needs the Pod Identity Agent add-on, which is what actually hands credentials to the pod:
>
> ```bash theme={null}
> aws eks create-addon --cluster-name CLUSTER_NAME --addon-name eks-pod-identity-agent
> ```
>
> And the IAM role's trust policy must let the EKS Pod Identity service assume it and tag the session (an IRSA-style OIDC trust policy does not work here):
>
> ```json theme={null}
> {
>   "Version": "2012-10-17",
>   "Statement": [
>     {
>       "Effect": "Allow",
>       "Principal": { "Service": "pods.eks.amazonaws.com" },
>       "Action": ["sts:AssumeRole", "sts:TagSession"]
>     }
>   ]
> }
> ```
>
> Then create the association:
>
> ```bash theme={null}
> aws eks create-pod-identity-association \
>   --cluster-name CLUSTER_NAME \
>   --namespace NAMESPACE \
>   --service-account KSA_NAME \
>   --role-arn arn:aws:iam::AWS_ACCOUNT_ID:role/BIFROST_ROLE_NAME
> ```
>
> Either way the pod receives a credentials source the AWS SDK default chain understands. A region is not guaranteed: IRSA on EKS usually injects AWS_REGION, but a self-managed webhook may not, and Pod Identity does not set one. If neither the environment nor instance metadata provides a region, set aws_region in the key or AWS_REGION in the pod. If deploying with the Bifrost Helm chart, set the annotation via serviceAccount.annotations - see [Helm - Google Vertex AI](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers.md).
