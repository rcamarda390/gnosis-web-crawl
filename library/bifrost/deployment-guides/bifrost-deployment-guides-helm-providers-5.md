---
title: "Provider Setup: Provider Setup (continued 8)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: Provider Setup (continued 8)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-4.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-6.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: Provider Setup (continued 8).

## Provider Setup (continued 8)

> >       envVar: "AWS_EXTERNAL_ID"
> > ```
> >
> > ```bash theme={null}
> > helm install bifrost bifrost/bifrost -f bedrock-assumerole-values.yaml
> > ```
>
> Batch API - S3 configuration
>
> ```yaml theme={null}
> bedrock_key_config:
>   region: "us-east-1"
>   access_key: "env.AWS_ACCESS_KEY_ID"
>   secret_key: "env.AWS_SECRET_ACCESS_KEY"
>   batch_s3_config:
>     buckets:
>       - bucket_name: "my-bedrock-batch-bucket"
>         prefix: "batch/"
>         is_default: true
> ```

## Provider Setup (continued 9)

> [tab] Google Vertex AI
>
> ### Google Vertex AI
>
> Vertex requires vertex_key_config with project_id and region. Three auth modes:
>
> > [tab] Service Account Key
> >
> > ```bash theme={null}
> > # Base64-encode the service account JSON
> > SA_JSON=$(cat service-account-key.json | base64 -w 0)
> >
> > kubectl create secret generic gcp-credentials \
> >   --from-literal=service-account-json="${SA_JSON}"
> > ```
> >
> > ```yaml theme={null}
> > # vertex-sa-values.yaml
> > image:
> >   tag: "v1.4.11"
> >
> > bifrost:
> >   providers:
> >     vertex:
> >       keys:
> >         - name: "vertex-sa-key"
> >           value: ""
> >           weight: 1
> >           models: ["*"]
> >           vertex_key_config:
> >             project_id: "env.VERTEX_PROJECT_ID"
> >             region: "us-central1"
> >             auth_credentials: "env.VERTEX_AUTH_CREDENTIALS"
> >
> >   providerSecrets:
> >     vertex-project-id:
> >       existingSecret: "gcp-credentials"
> >       key: "project-id"
> >       envVar: "VERTEX_PROJECT_ID"
> >     vertex-sa:
> >       existingSecret: "gcp-credentials"
> >       key: "service-account-json"
> >       envVar: "VERTEX_AUTH_CREDENTIALS"
> > ```
> >
> > ```bash theme={null}
> > helm install bifrost bifrost/bifrost -f vertex-sa-values.yaml
> > ```
>
> > [tab] GKE Workload Identity / ADC
> >
> > When auth_credentials is omitted, Bifrost calls google.FindDefaultCredentials - which resolves to:
> >
> > * GKE Workload Identity (recommended)
> > * GCE metadata server (on Compute Engine / Cloud Run)
> > * GOOGLE_APPLICATION_CREDENTIALS path
> > * gcloud auth application-default login (developer machines)
> >
> > Step 1 - Annotate the service account (GKE Workload Identity)
> >
> > ```bash theme={null}
> > gcloud iam service-accounts add-iam-policy-binding \
> >   bifrost-sa@my-project.iam.gserviceaccount.com \
> >   --role roles/iam.workloadIdentityUser \
> >   --member "serviceAccount:my-project.svc.id.goog[default/bifrost]"
> > ```
> >
