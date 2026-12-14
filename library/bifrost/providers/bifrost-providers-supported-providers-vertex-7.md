---
title: "Vertex AI: 4. AWS Workload Identity Federation (EKS) (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: 4. AWS Workload Identity Federation (EKS) (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-6.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-8.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: 4. AWS Workload Identity Federation (EKS) (cont. 2).

## 4. AWS Workload Identity Federation (EKS) (cont. 2)

> [tab] API
>
> ```bash theme={null}
> # Step 1: Create the provider
> curl -X POST http://localhost:8080/api/providers \
>   -H "Content-Type: application/json" \
>   -d '{"provider": "vertex"}'
>
> # Step 2: Create a key (AWS Workload Identity Federation)
> curl -X POST http://localhost:8080/api/providers/vertex/keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "vertex-eks-key",
>     "value": "",
>     "models": ["*"],
>     "weight": 1.0,
>     "vertex_key_config": {
>       "project_id": "env.VERTEX_PROJECT_ID",
>       "region": "us-central1",
>       "aws_workload_identity": {
>         "audience": "//iam.googleapis.com/projects/123456789012/locations/global/workloadIdentityPools/eks-pool/providers/aws",
>         "service_account_email": "bifrost-vertex@my-gcp-project.iam.gserviceaccount.com"
>       }
>     }
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "vertex": {
>       "keys": [
>         {
>           "name": "vertex-eks-key",
>           "value": "",
>           "models": ["*"],
>           "weight": 1.0,
>           "vertex_key_config": {
>             "project_id": "env.VERTEX_PROJECT_ID",
>             "region": "us-central1",
>             "aws_workload_identity": {
>               "audience": "//iam.googleapis.com/projects/123456789012/locations/global/workloadIdentityPools/eks-pool/providers/aws",
>               "service_account_email": "bifrost-vertex@my-gcp-project.iam.gserviceaccount.com"
>             }
>           }
>         }
>       ]
>     }
>   }
> }
> ```

## 4. AWS Workload Identity Federation (EKS) (cont. 3)

> [tab] Go SDK
>
> ```go theme={null}
> func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
>     switch provider {
>     case schemas.Vertex:
>         return []schemas.Key{
>             {
>                 Value:  schemas.SecretVar{},
>                 Models: []string{"*"},
>                 Weight: 1.0,
>                 VertexKeyConfig: &schemas.VertexKeyConfig{
>                     ProjectID: *schemas.NewSecretVar("env.VERTEX_PROJECT_ID"),
>                     Region:    *schemas.NewSecretVar("us-central1"),
>                     AWSWorkloadIdentity: &schemas.VertexAWSWorkloadIdentityConfig{
>                         Audience:            *schemas.NewSecretVar("//iam.googleapis.com/projects/123456789012/locations/global/workloadIdentityPools/eks-pool/providers/aws"),
>                         ServiceAccountEmail: schemas.NewSecretVar("bifrost-vertex@my-gcp-project.iam.gserviceaccount.com"),
>                     },
>                 },
>             },
>         }, nil
>     }
>     return nil, fmt.Errorf("provider %s not supported", provider)
> }
> ```

## GKE Workload Identity Federation

When running Bifrost on GKE, [Workload Identity Federation](https://cloud.google.com/kubernetes-engine/docs/concepts/workload-identity) (WIF) lets pods authenticate to Vertex AI without managing service account keys. The pod inherits an IAM identity through the Kubernetes ServiceAccount, and Bifrost picks it up automatically via Application Default Credentials.

What you need:

1. The GCP-side prerequisites below (API enabled, IAM service account, WIF binding)
2. A Bifrost Vertex key using "Service Account (Attached)" auth - see Application Default Credentials for Web UI, API, config.json, and Go SDK setup. For Helm, see [Helm - Google Vertex AI](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers.md).
3. The Kubernetes ServiceAccount annotated for WIF:

```bash theme={null}
kubectl annotate serviceaccount KSA_NAME \
  --namespace NAMESPACE \
  iam.gke.io/gcp-service-account=IAM_SA_NAME@PROJECT_ID.iam.gserviceaccount.com
```

Replace IAM_SA_NAME with the IAM Service Account created in Step 3 below.
