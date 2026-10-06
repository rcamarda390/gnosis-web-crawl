---
title: "Quick Start"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Quick Start."
relates_to: ["bifrost-deployment-guides-helm-2"]
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/helm.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Quick Start.

> Deploy Bifrost on Kubernetes using the official Helm chart - quickstart for OSS and Enterprise

<Note>
  **Latest Chart Version**: [View on Artifact Hub](https://artifacthub.io/packages/helm/bifrost/bifrost)
</Note>

<Tabs>
  <Tab title="OSS">
    ## Prerequisites

    * Kubernetes cluster (v1.19+)
    * `kubectl` configured
    * Helm 3.2.0+ installed
    * Persistent Volume provisioner (required for SQLite; optional for Postgres-only)

    <Note>
      If you use PostgreSQL for Bifrost storage, ensure the database is UTF8 encoded. See [PostgreSQL UTF8 Requirement](../quickstart/gateway/setting-up#postgresql-utf8-requirement).
    </Note>

    ## Step 1 - Add the Helm Repository

    ```bash theme={null}
    helm repo add bifrost https://maximhq.github.io/bifrost/helm-charts
    helm repo update
    ```

    ## Step 2 - Install

    <Note>
      The Helm chart ships ready-made values files under `helm-charts/bifrost/values-examples/`.
      For example: `sqlite-only.yaml`, `production-ha.yaml`, `external-postgres.yaml`, and `secrets-from-k8s.yaml`.
      See the full list here: [https://github.com/maximhq/bifrost/tree/main/helm-charts/bifrost/values-examples](https://github.com/maximhq/bifrost/tree/main/helm-charts/bifrost/values-examples)
    </Note>

    <Tabs>
      <Tab title="Minimal (SQLite)">
        Fastest way to get running. Bifrost deploys as a StatefulSet with a 10Gi PVC for SQLite.

        ```bash theme={null}
        kubectl create secret generic bifrost-encryption-key \
          --from-literal=encryption-key="$(openssl rand -base64 32)"

        helm install bifrost bifrost/bifrost \
          --set image.tag=v1.4.11 \
          --set bifrost.encryptionKeySecret.name="bifrost-encryption-key" \
          --set bifrost.encryptionKeySecret.key="encryption-key"
        ```
      </Tab>

      <Tab title="With a Provider Key">
        Add your first provider key at install time:

## Quick Start (continued 1)

        ```bash theme={null}
        kubectl create secret generic bifrost-encryption-key \
          --from-literal=encryption-key="$(openssl rand -base64 32)"

        kubectl create secret generic provider-keys \
          --from-literal=openai-api-key='sk-your-key'

        helm install bifrost bifrost/bifrost \
          --set image.tag=v1.4.11 \
          --set bifrost.encryptionKeySecret.name="bifrost-encryption-key" \
          --set bifrost.encryptionKeySecret.key="encryption-key" \
          --set 'bifrost.providers.openai.keys[0].name=primary' \
          --set 'bifrost.providers.openai.keys[0].value=env.OPENAI_API_KEY' \
          --set 'bifrost.providers.openai.keys[0].weight=1' \
          --set bifrost.providerSecrets.openai.existingSecret="provider-keys" \
          --set bifrost.providerSecrets.openai.key="openai-api-key" \
          --set bifrost.providerSecrets.openai.envVar="OPENAI_API_KEY"
        ```
      </Tab>

      <Tab title="Production (PostgreSQL + HA)">
        High-availability setup - 3 replicas, PostgreSQL, autoscaling, ingress.

        ```bash theme={null}
        # 1. Create secrets
        kubectl create secret generic bifrost-encryption-key \
          --from-literal=encryption-key="$(openssl rand -base64 32)"

        kubectl create secret generic postgres-credentials \
          --from-literal=password="$(openssl rand -base64 32)"

        kubectl create secret generic provider-keys \
          --from-literal=openai-api-key='sk-...'
        ```
