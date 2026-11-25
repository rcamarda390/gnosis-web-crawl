---
title: "Quick Start"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Quick Start."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-2.md
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/helm.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start.

> Deploy Bifrost on Kubernetes using the official Helm chart - quickstart for OSS and Enterprise

> [!NOTE]
>
> Latest Chart Version: [View on Artifact Hub](https://artifacthub.io/packages/helm/bifrost/bifrost)

## Quick Start (continued 1)

> [tab] OSS
>
> ## Prerequisites
>
> * Kubernetes cluster (v1.19+)
>
> * kubectl configured
>
> * Helm 3.2.0+ installed
>
> * Persistent Volume provisioner (required for SQLite; optional for Postgres-only)
>
> > [!NOTE]
> >
> > If you use PostgreSQL for Bifrost storage, ensure the database is UTF8 encoded. See [PostgreSQL UTF8 Requirement](https://docs.getbifrost.ai/quickstart/gateway/setting-up.md#postgresql-utf8-requirement).
>
> ## Step 1 - Add the Helm Repository
>
> ```bash theme={null}
> helm repo add bifrost https://maximhq.github.io/bifrost/helm-charts
> helm repo update
> ```
>
> ## Step 2 - Install
>
> > [!NOTE]
> >
> > The Helm chart ships ready-made values files under helm-charts/bifrost/values-examples/.
> > For example: sqlite-only.yaml, production-ha.yaml, external-postgres.yaml, and secrets-from-k8s.yaml.
> > See the full list here: [https://github.com/maximhq/bifrost/tree/main/helm-charts/bifrost/values-examples](https://github.com/maximhq/bifrost/tree/main/helm-charts/bifrost/values-examples)
>
> > [tab] Minimal (SQLite)
> >
> > Fastest way to get running. Bifrost deploys as a StatefulSet with a 10Gi PVC for SQLite.
> >
> > ```bash theme={null}
> > kubectl create secret generic bifrost-encryption-key \
> >   --from-literal=encryption-key="$(openssl rand -base64 32)"
> >
> > helm install bifrost bifrost/bifrost \
> >   --set image.tag=v1.4.11 \
> >   --set bifrost.encryptionKeySecret.name="bifrost-encryption-key" \
> >   --set bifrost.encryptionKeySecret.key="encryption-key"
> > ```
>
> > [tab] With a Provider Key
> >
> > Add your first provider key at install time:
> >
> > ```bash theme={null}
> > kubectl create secret generic bifrost-encryption-key \
> >   --from-literal=encryption-key="$(openssl rand -base64 32)"
> >
> > kubectl create secret generic provider-keys \
> >   --from-literal=openai-api-key='sk-your-key'
> >
> > helm install bifrost bifrost/bifrost \
> >   --set image.tag=v1.4.11 \
