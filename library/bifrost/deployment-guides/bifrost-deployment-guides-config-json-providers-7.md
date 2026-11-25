---
title: "Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 10)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 10)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-6.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-8.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 10).

## OAuth-minted keys (oauth_key_config) (cont. 10)

> [tab] Google Vertex AI
>
> ### Google Vertex AI
>
> Vertex requires vertex_key_config with project_id and region. Three auth modes:
>
> > [tab] Service Account Key
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "vertex": {
> >       "keys": [
> >         {
> >           "name": "vertex-sa",
> >           "value": "",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "vertex_key_config": {
> >             "project_id": "env.VERTEX_PROJECT_ID",
> >             "region": "us-central1",
> >             "auth_credentials": "env.VERTEX_AUTH_CREDENTIALS"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
> >
> > VERTEX_AUTH_CREDENTIALS should contain the base64-encoded service account JSON.
>
> > [tab] GKE Workload Identity / ADC
> >
> > When auth_credentials is omitted, Bifrost calls google.FindDefaultCredentials - which resolves to GKE Workload Identity, GCE metadata server, or gcloud auth application-default login.
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "vertex": {
> >       "keys": [
> >         {
> >           "name": "vertex-workload-identity",
> >           "value": "",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "vertex_key_config": {
> >             "project_id": "my-gcp-project",
> >             "region": "us-central1"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
>
> > [tab] AWS Workload Identity (EKS)
> >
> > When Bifrost runs on AWS, aws_workload_identity federates the workload's IAM role (EKS IRSA / Pod Identity, ECS task role, EC2 instance profile) into a GCP token through a Workload Identity Pool AWS provider. No service account key and no AWS access key are stored. See [AWS Workload Identity Federation](https://docs.getbifrost.ai/providers/supported-providers/vertex.md#aws-workload-identity-federation) for the GCP and AWS setup.
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "vertex": {

## OAuth-minted keys (oauth_key_config) (cont. 11)

> >       "keys": [
> >         {
> >           "name": "vertex-eks",
> >           "value": "",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "vertex_key_config": {
> >             "project_id": "my-gcp-project",
> >             "region": "us-central1",
> >             "aws_workload_identity": {
> >               "audience": "//iam.googleapis.com/projects/123456789012/locations/global/workloadIdentityPools/eks-pool/providers/aws",
> >               "service_account_email": "bifrost-vertex@my-gcp-project.iam.gserviceaccount.com"
> >             }
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
> >
> > Omit service_account_email to call Vertex AI as the federated principal directly. aws_region and aws_role_arn are optional overrides.
