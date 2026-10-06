---
title: "Vertex AI: 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 3)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Vertex AI: 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 3)."
relates_to: ["bifrost-providers-supported-providers-vertex", "bifrost-providers-supported-providers-vertex-4", "bifrost-providers-supported-providers-vertex-6"]
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Vertex AI: 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 3).

## 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 3)

  <Tab title="Go SDK">
    ```go theme={null}
    func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
        switch provider {
        case schemas.Vertex:
            return []schemas.Key{
                {
                    Value:  *schemas.NewSecretVar("env.VERTEX_API_KEY"), // only when using Gemini or fine-tuned models
                    Models: []string{"gemini-pro", "gemini-2.0-flash", "my-fine-tuned-model"},
                    Weight: 1.0,
                    Aliases: schemas.KeyAliases{
                        "my-fine-tuned-model": "123456789",
                    },
                    VertexKeyConfig: &schemas.VertexKeyConfig{
                        ProjectID:     *schemas.NewSecretVar("env.VERTEX_PROJECT_ID"),
                        ProjectNumber: *schemas.NewSecretVar("env.VERTEX_PROJECT_NUMBER"), // required for fine-tuned models
                        Region:        *schemas.NewSecretVar("us-central1"),
                    },
                },
            }, nil
        }
        return nil, fmt.Errorf("provider %s not supported", provider)
    }
    ```
  </Tab>
</Tabs>

<Note>
  Vertex AI support for fine-tuned models is currently in beta. Requests to
  non-Gemini fine-tuned models may fail, so please test and report any issues.
</Note>

**`vertex_key_config` fields:**

| Field | Required | Description |
| - | - | - |
| `project_id` | Yes | Google Cloud project ID |
| `region` | Yes | GCP region (e.g., `us-central1`, `eu-west1`, `global`) |
| `auth_credentials` | No | Service account JSON string (leave empty for ADC) |
| `project_number` | No | GCP project number (required for fine-tuned models) |
| `force_single_region` | No | When `true`, always call `region` and skip multi-region promotion of multi-region-only models |

**Key-level fields:**

## 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 4)

| Field | Required | Description |
| - | - | - |
| `value` | No | Vertex API key (Gemini and fine-tuned models only; leave empty for Service Account / ADC) |
| `aliases` | No | Map model names to fine-tuned model IDs or endpoint identifiers (v1.5.0-prerelease2+) |
| `models` | Yes | Models this key can serve; use `["*"]` to allow all |

***

## GKE Workload Identity Federation

When running Bifrost on GKE, [Workload Identity Federation](https://cloud.google.com/kubernetes-engine/docs/concepts/workload-identity) (WIF) lets pods authenticate to Vertex AI without managing service account keys. The pod inherits an IAM identity through the Kubernetes ServiceAccount, and Bifrost picks it up automatically via [Application Default Credentials](#2-application-default-credentials).

**What you need:**

1. The GCP-side prerequisites below (API enabled, IAM service account, WIF binding)
2. A Bifrost Vertex key using **"Service Account (Attached)"** auth - see [Application Default Credentials](#2-application-default-credentials) for Web UI, API, config.json, and Go SDK setup. For Helm, see [Helm - Google Vertex AI](/deployment-guides/helm/providers#google-vertex-ai).
3. The Kubernetes ServiceAccount annotated for WIF:

```bash theme={null}
kubectl annotate serviceaccount KSA_NAME \
  --namespace NAMESPACE \
  iam.gke.io/gcp-service-account=IAM_SA_NAME@PROJECT_ID.iam.gserviceaccount.com
```

Replace `IAM_SA_NAME` with the IAM Service Account created in [Step 3](#gcp-prerequisites) below.
