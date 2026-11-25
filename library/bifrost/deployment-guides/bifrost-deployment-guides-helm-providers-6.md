---
title: "Provider Setup: Provider Setup (continued 10)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: Provider Setup (continued 10)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-7.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: Provider Setup (continued 10).

## Provider Setup (continued 10)

> > ```yaml theme={null}
> > serviceAccount:
> >   annotations:
> >     iam.gke.io/gcp-service-account: "bifrost-sa@my-project.iam.gserviceaccount.com"
> > ```
> >
> > Step 2 - Values file
> >
> > ```yaml theme={null}
> > # vertex-wli-values.yaml
> > image:
> >   tag: "v1.4.11"
> >
> > serviceAccount:
> >   annotations:
> >     iam.gke.io/gcp-service-account: "bifrost-sa@my-project.iam.gserviceaccount.com"
> >
> > bifrost:
> >   providers:
> >     vertex:
> >       keys:
> >         - name: "vertex-workload-identity"
> >           value: ""
> >           weight: 1
> >           models: ["*"]
> >           vertex_key_config:
> >             project_id: "my-gcp-project"
> >             region: "us-central1"
> >             # auth_credentials intentionally omitted → ADC lookup
> > ```
> >
> > ```bash theme={null}
> > helm install bifrost bifrost/bifrost -f vertex-wli-values.yaml
> > ```
>
> > [tab] AWS Workload Identity (EKS)
> >
> > When the chart runs on EKS, aws_workload_identity federates the pod's IAM role into a GCP token through a Workload Identity Pool AWS provider - no service account key, no AWS access key. The GCP pool, provider and IAM grant are described in [AWS Workload Identity Federation](https://docs.getbifrost.ai/providers/supported-providers/vertex.md#aws-workload-identity-federation).
> >
> > Step 1 - Attach the IAM role to the pod (IRSA shown; EKS Pod Identity works the same way without the annotation)
> >
> > ```yaml theme={null}
> > serviceAccount:
> >   annotations:
> >     eks.amazonaws.com/role-arn: "arn:aws:iam::123456789012:role/bifrost-vertex"
> > ```
> >
> > Step 2 - Values file
> >
> > ```yaml theme={null}
> > # vertex-aws-wif-values.yaml
> > image:
> >   tag: "v1.4.11"
> >
> > serviceAccount:
> >   annotations:
> >     eks.amazonaws.com/role-arn: "arn:aws:iam::123456789012:role/bifrost-vertex"
> >
> > bifrost:
> >   providers:
> >     vertex:
> >       keys:
> >         - name: "vertex-eks"
> >           value: ""
> >           weight: 1

## Provider Setup (continued 11)

> >           models: ["*"]
> >           vertex_key_config:
> >             project_id: "my-gcp-project"
> >             region: "us-central1"
> >             aws_workload_identity:
> >               audience: "//iam.googleapis.com/projects/123456789012/locations/global/workloadIdentityPools/eks-pool/providers/aws"
> >               # Omit to call Vertex AI as the federated principal directly
> >               service_account_email: "bifrost-vertex@my-gcp-project.iam.gserviceaccount.com"
> > ```
> >
> > ```bash theme={null}
> > helm install bifrost bifrost/bifrost -f vertex-aws-wif-values.yaml
> > ```
