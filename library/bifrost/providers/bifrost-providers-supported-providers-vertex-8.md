---
title: "Vertex AI: GCP Prerequisites"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: GCP Prerequisites."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-7.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-9.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: GCP Prerequisites.

## GCP Prerequisites

> [accordion] Step 1: Enable the Vertex AI API
>
> The Vertex AI API must be enabled in your project. Search for aiplatform in the [API Library](https://console.cloud.google.com/apis/library) or run:
>
> ```bash theme={null}
> gcloud services enable aiplatform.googleapis.com --project=PROJECT_ID
> ```
>
> WIF uses the IAM Credentials API for token exchange. Enable it as well:
>
> ```bash theme={null}
> gcloud services enable iamcredentials.googleapis.com --project=PROJECT_ID
> ```

> [accordion] Step 2: Enable Workload Identity on GKE
>
> Autopilot clusters: WIF is always enabled. Skip this step.
>
> Standard clusters: Enable the workload identity pool and GKE metadata server:
>
> ```bash theme={null}
> # Enable Workload Identity on the cluster
> gcloud container clusters update CLUSTER_NAME \
>   --location=LOCATION \
>   --workload-pool=PROJECT_ID.svc.id.goog
>
> # Enable GKE metadata server on each node pool
> gcloud container node-pools update NODEPOOL_NAME \
>   --cluster=CLUSTER_NAME \
>   --location=LOCATION \
>   --workload-metadata=GKE_METADATA
> ```
>
> Verify:
>
> ```bash theme={null}
> gcloud container clusters describe CLUSTER_NAME \
>   --location=LOCATION \
>   --format="value(workloadIdentityConfig.workloadPool)"
> # Expected: PROJECT_ID.svc.id.goog
> ```

> [accordion] Step 3: Create an IAM Service Account and grant Vertex access
>
> Create a dedicated IAM Service Account (or use an existing one) and grant it the Vertex AI User role:
>
> ```bash theme={null}
> # Create the service account
> gcloud iam service-accounts create IAM_SA_NAME \
>   --display-name="Bifrost Vertex AI" \
>   --project=PROJECT_ID
>
> # Grant Vertex AI access
> gcloud projects add-iam-policy-binding PROJECT_ID \
>   --member="serviceAccount:IAM_SA_NAME@PROJECT_ID.iam.gserviceaccount.com" \
>   --role="roles/aiplatform.user"
> ```

## GCP Prerequisites (cont. 1)

> [accordion] Step 4: Bind the Kubernetes ServiceAccount to the IAM Service Account
>
> Allow the Kubernetes ServiceAccount to impersonate the IAM Service Account:
>
> ```bash theme={null}
> gcloud iam service-accounts add-iam-policy-binding \
>   IAM_SA_NAME@PROJECT_ID.iam.gserviceaccount.com \
>   --role="roles/iam.workloadIdentityUser" \
>   --member="serviceAccount:PROJECT_ID.svc.id.goog[NAMESPACE/KSA_NAME]"
> ```
>
> Replace NAMESPACE and KSA_NAME with your Bifrost pod's namespace and Kubernetes ServiceAccount name.
>
> Then annotate the Kubernetes ServiceAccount so GKE knows which IAM identity to map:
>
> ```bash theme={null}
> kubectl annotate serviceaccount KSA_NAME \
>   --namespace NAMESPACE \
>   iam.gke.io/gcp-service-account=IAM_SA_NAME@PROJECT_ID.iam.gserviceaccount.com
> ```
>
> If deploying with the Bifrost Helm chart, set the annotation via serviceAccount.annotations in your values file - see [Helm - Google Vertex AI](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers.md) for the full example.

## Verify

From inside the Bifrost pod, confirm the GKE metadata server returns a token:

```bash theme={null}
kubectl exec -n NAMESPACE POD_NAME -- \
  wget -qO- --header="Metadata-Flavor: Google" \
  "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token"
```

Replace NAMESPACE and POD_NAME with your Bifrost namespace and any running Bifrost pod name (e.g., bifrost-0 for a StatefulSet or use kubectl get pods -n NAMESPACE to find it).

A JSON response with an access_token field confirms WIF is working. Then send a request through Bifrost to a Vertex model (e.g., vertex/gemini-2.5-flash) to verify end-to-end.
