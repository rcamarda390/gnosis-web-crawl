---
title: "GCP Deployment"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/enterprise/gcp.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use GCP Deployment."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-enterprise-gcp-2.md
---

# GCP Deployment

> Source: https://docs.getbifrost.ai/deployment-guides/enterprise/gcp.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GCP Deployment.

> Deploy Bifrost Enterprise on GCP using Artifact Registry with Workload Identity

Bifrost Enterprise images for GCP customers are distributed through GCP Artifact Registry, enabling native Workload Identity for secure, keyless authentication.

## Architecture

```mermaid theme={null}
flowchart LR
    subgraph GCP[GCP Project]
        subgraph GKE[GKE Cluster]
            Pod[Bifrost Pod]
            KSA[K8s ServiceAccount]
        end
        GSA[GCP Service Account]
        AR[Artifact Registry<br/>Bifrost Images]
    end

    KSA -->|Workload Identity| GSA
    Pod -->|Impersonates| GSA
    GSA -->|Pull Permission| AR
    AR -->|Image| Pod
```

## Prerequisites

* GKE cluster (v1.24+) with Workload Identity enabled
* gcloud CLI configured with appropriate permissions
* kubectl configured for your GKE cluster
* Your GCP project allowlisted by Bifrost team

> [!NOTE]
>
> Contact the Bifrost team with your GCP project ID and service account email to get access configured.

## Workload Identity (Recommended)

Workload Identity provides the most secure authentication method for GKE deployments by eliminating the need for service account keys.

## Step 1: Enable Workload Identity on GKE

If not already enabled, enable Workload Identity on your cluster:

```bash theme={null}
# For existing cluster
gcloud container clusters update YOUR_CLUSTER_NAME \
  --region=YOUR_REGION \
  --workload-pool=YOUR_PROJECT_ID.svc.id.goog

# Verify Workload Identity is enabled
gcloud container clusters describe YOUR_CLUSTER_NAME \
  --region=YOUR_REGION \
  --format="value(workloadIdentityConfig.workloadPool)"
```

## Step 2: Create GCP Service Account

Create a service account that will be used to pull images:

```bash theme={null}
# Create service account
gcloud iam service-accounts create bifrost-pull-sa \
  --display-name="Bifrost Image Pull SA" \
  --project=YOUR_PROJECT_ID
```

## Step 3: Request Access from Bifrost Team

Provide the following to the Bifrost team:

* Your GCP project ID
* Service account email: bifrost-pull-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com

The Bifrost team will grant the necessary permissions to pull images from the registry.

## Step 4: Create Namespace and ServiceAccount

```bash theme={null}
kubectl create namespace bifrost
```

```yaml theme={null}
apiVersion: v1
kind: ServiceAccount
metadata:
  name: bifrost-sa
  namespace: bifrost
  annotations:
    iam.gke.io/gcp-service-account: bifrost-pull-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com
```

## Step 5: Bind Kubernetes SA to GCP SA

Allow the Kubernetes ServiceAccount to impersonate the GCP Service Account:

```bash theme={null}
gcloud iam service-accounts add-iam-policy-binding \
  bifrost-pull-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com \
  --role=roles/iam.workloadIdentityUser \
  --member="serviceAccount:YOUR_PROJECT_ID.svc.id.goog[bifrost/bifrost-sa]"
```
