---
title: "Vertex AI: Troubleshooting"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Vertex AI: Troubleshooting."
relates_to: ["bifrost-providers-supported-providers-vertex", "bifrost-providers-supported-providers-vertex-6", "bifrost-providers-supported-providers-vertex-8"]
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Vertex AI: Troubleshooting.

## Troubleshooting

| Symptom | Likely Cause | Fix |
| - | - | - |
| `"could not find default credentials"` | GKE metadata server not enabled, or Kubernetes ServiceAccount missing WIF annotation | Enable GKE metadata server on the node pool ([Step 2](#gcp-prerequisites)); verify the `iam.gke.io/gcp-service-account` annotation on the ServiceAccount ([Step 4](#gcp-prerequisites)) |
| `403 Forbidden` from Vertex API | IAM Service Account lacks Vertex permissions | Grant `roles/aiplatform.user` to the IAM Service Account |
| `403` during token exchange | WIF binding missing | Run the `add-iam-policy-binding` command from Step 4; confirm `roles/iam.workloadIdentityUser` is granted |
| Wrong project or region errors | Bifrost config mismatch | Check `project_id` and `region` in the Vertex key configuration |

***

## Beta Headers

For Anthropic models on Vertex AI, Bifrost validates `anthropic-beta` headers and drops unsupported headers from the request.

**Supported**: `computer-use-*`, `compact-*`, `context-management-*`, `interleaved-thinking-*`, `context-1m-*`

**Not supported**: `structured-outputs-*`, `advanced-tool-use-*`, `mcp-client-*`, `prompt-caching-scope-*`, `files-api-*`, `skills-*`, `fast-mode-*`, `redact-thinking-*`

You can override these defaults per provider via the **Beta Headers** tab in provider configuration or via [`beta_header_overrides`](/quickstart/gateway/provider-configuration#beta-header-overrides). See the full support matrix in the [Anthropic provider docs](/providers/supported-providers/anthropic#beta-headers).

<Frame>
  <img src="https://mintcdn.com/bifrost/ywAmWSjmbrf-3qJw/media/vertex-ai-setting-anthropic-beta-headers.png?fit=max&auto=format&n=ywAmWSjmbrf-3qJw&q=85&s=de22d93722e5dfaff8cab60b70d516d9" alt="Vertex AI Beta Headers configuration tab showing supported and unsupported Anthropic beta features with override options" width="2318" height="2648" data-path="media/vertex-ai-setting-anthropic-beta-headers.png" />
</Frame>

***

## 1. Chat Completions

## Request Parameters

### Core Parameter Mapping

| Parameter | Vertex Handling | Notes |
| - | - | - |
| `model` | Maps to Vertex model ID | Region-specific endpoint constructed automatically |
| All other params | Model-specific conversion | Converted per underlying provider (Gemini/Anthropic) |

### Key Configuration

The key configuration for Vertex requires Google Cloud credentials:

```json theme={null}
{
  "vertex_key_config": {
    "project_id": "my-gcp-project",
    "region": "us-central1",
    "auth_credentials": "{service-account-json}"
  }
}
```

**Configuration Details**:

* `project_id` - GCP project ID (required)
* `region` - GCP region for API endpoints (required)
  * Examples: `us-central1`, `us-west1`, `eu-west1`, `global`
* `auth_credentials` - Service account JSON credentials (optional if using default credentials)

### Authentication Methods

1. **Service Account JSON** (recommended for production)

   ```json theme={null}
   { "auth_credentials": "{full-service-account-json}" }
   ```

2. **Application Default Credentials** (for local development)
   * Requires `GOOGLE_APPLICATION_CREDENTIALS` environment variable
   * Leave `auth_credentials` empty

## Gemini Models

When using Google's Gemini models, Bifrost converts requests to Gemini's API format.

### Parameter Mapping for Gemini

All Gemini-compatible parameters are supported. Special handling includes:

* **System prompts**: Converted to Gemini's system message format
* **Tool usage**: Mapped to Gemini's function calling format
* **Streaming**: Uses Gemini's streaming protocol

Refer to [Gemini documentation](/providers/supported-providers/gemini) for detailed conversion details.
