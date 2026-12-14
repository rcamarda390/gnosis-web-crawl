---
title: "Vertex AI: 1. Service Account JSON (Recommended for Production)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: 1. Service Account JSON (Recommended for Production)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-3.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: 1. Service Account JSON (Recommended for Production).

## 1. Service Account JSON (Recommended for Production)

Provide a credential JSON string in auth_credentials. The JSON must contain a type field. Supported types: service_account (most common), impersonated_service_account, authorized_user, external_account, external_account_authorized_user. The document names the token, impersonation and credential-source URLs the Google client dials, so setting, changing or removing it through the API is held to the same rule as a key endpoint: a request admitted without any credential check (dashboard authentication disabled or unconfigured, or a whitelisted route) is refused with 403. A request that passed a credential check may set it: an authenticated admin session, or, while the setup lock is active, a request carrying the configured setup token (see [Provider endpoint URLs](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices.md)).

> [!NOTE]
>
> An external_account JSON (a Workload Identity Federation credential config) is accepted here
> too. File, URL and executable credential_source shapes, for example a projected Kubernetes
> ServiceAccount token, are handled by Google's library as-is. The AWS shape
> ("environment_id": "aws1", produced by gcloud ... create-cred-config --aws) is resolved by
> Bifrost through the AWS SDK default chain, so it works on EKS with IRSA or Pod Identity exactly
> like AWS Workload Identity Federation; the structured
> block is the recommended form because it needs no credential file.

## 1. Service Account JSON (Recommended for Production) (cont. 1)

> [tab] Web UI
>
> Google Vertex AI Service Account (JSON) authentication setup in the Bifrost Web UI showing Project ID, Region, and Auth Credentials fields
>
> 1. Navigate to "Model Providers" → "Configurations" → "Google Vertex"
> 2. Click "Add Key" (or edit an existing key)
> 3. Under Authentication Method, select "Service Account (JSON)"
> 4. Set Project ID: Your Google Cloud project ID
> 5. Set Project Number (Required only for fine-tuned models): Your GCP project number; leave blank for standard models
> 6. Set Region: e.g., us-central1
> 7. Set Auth Credentials: Paste your service account JSON or reference an env var (e.g., env.VERTEX_CREDENTIALS)
> 8. Configure Aliases: Map model names to fine-tuned model IDs (if using fine-tuned models)
> 9. Save

> [tab] API
>
> ```bash theme={null}
> # Step 1: Create the provider
> curl -X POST http://localhost:8080/api/providers \
>   -H "Content-Type: application/json" \
>   -d '{"provider": "vertex"}'
>
> # Step 2: Create a key (Service Account JSON)
> curl -X POST http://localhost:8080/api/providers/vertex/keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "vertex-sa-key",
>     "value": "",
>     "models": ["*"],
>     "weight": 1.0,
>     "vertex_key_config": {
>       "project_id": "env.VERTEX_PROJECT_ID",
>       "region": "us-central1",
>       "auth_credentials": "env.VERTEX_CREDENTIALS"
>     }
>   }'
> ```
>
> > [!NOTE]
> >
> > On v1.4.x, two differences apply: - Pass keys directly in the `POST
> >         /api/providers body - there is no separate /api/providers/{provider}/keys`
> > endpoint. - Use deployments inside vertex_key_config instead of the
> > top-level aliases field for fine-tuned model mappings.
