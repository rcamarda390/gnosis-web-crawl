---
title: "Azure Kubernetes Service"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/aks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure Kubernetes Service."
relates_to: ["bifrost-deployment-guides-platforms-aks-2"]
---

# Azure Kubernetes Service

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/aks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure Kubernetes Service.

> Deploy Bifrost to an existing Azure Kubernetes Service cluster

This guide deploys Bifrost to an existing AKS cluster using the Helm chart. It covers the Bifrost image, secrets, storage, database connection, service exposure, verification, and scaling.

<Note>
  The Helm configuration is validated in the repository. The complete guide is not continuously exercised in a live Azure subscription, so test the selected values in a non-production cluster before rollout.
</Note>

## Bifrost on AKS

| Bifrost setting | AKS configuration |
| - | - |
| Container | OSS or supplied Enterprise image on `linux/amd64` or `linux/arm64` Linux nodes |
| HTTP and health | `ClusterIP` Service on `8080/TCP`; `GET /health` |
| SQLite (OSS only) | One replica and a `ReadWriteOnce` managed disk or another compatible CSI volume |
| PostgreSQL | PostgreSQL 16 or later reachable from the cluster, inside or outside Azure |
| External access | Gateway API, ingress, Service `LoadBalancer`, service mesh, Application Gateway, or external proxy |
| Enterprise mesh | Kubernetes discovery plus bidirectional `10101/TCP+UDP` and `10102/TCP` |
| Image pull | Public Docker Hub for OSS; customer Enterprise registry federation/pull secret from [Enterprise Azure](/deployment-guides/enterprise/azure) |

Bifrost Enterprise requires PostgreSQL 16 or later for both stores and does not support SQLite. The SQLite path below is available only for OSS deployments.

## Deploy Bifrost

The commands below use an existing AKS cluster and PostgreSQL database. Run them from Bash after replacing every value inside angle brackets.

## Step 1: Connect to AKS

```bash theme={null}
export AZURE_RESOURCE_GROUP='<AZURE_RESOURCE_GROUP>'
export AKS_CLUSTER='<AKS_CLUSTER_NAME>'
export BIFROST_VERSION='<BIFROST_VERSION>'
az aks get-credentials \
  --resource-group "${AZURE_RESOURCE_GROUP}" \
  --name "${AKS_CLUSTER}"

kubectl get nodes
helm version
```

Continue only after the nodes report `Ready`.

## Step 2: Create secrets and Helm values

The encryption key protects persisted credentials. Create it once, keep it unchanged after Bifrost writes encrypted data, and use the same value for every replica. Replacing the key makes existing encrypted values unreadable.

```bash theme={null}
kubectl create namespace bifrost \
  --dry-run=client -o yaml | kubectl apply -f -

read -r -s -p 'Stable Bifrost encryption key: ' BIFROST_ENCRYPTION_KEY; echo
kubectl create secret generic bifrost-encryption \
  --namespace bifrost \
  --from-literal=encryption-key="${BIFROST_ENCRYPTION_KEY}" \
  --dry-run=client -o yaml | kubectl apply -f -
unset BIFROST_ENCRYPTION_KEY
```

Choose the storage configuration for this deployment:

<Tabs>
  <Tab title="PostgreSQL">
    ```bash theme={null}
    export POSTGRES_HOST='<POSTGRES_HOST>'
    export POSTGRES_PORT='5432'
    export POSTGRES_USER='<POSTGRES_USER>'
    export POSTGRES_DATABASE='<POSTGRES_DATABASE>'

    read -r -s -p 'PostgreSQL password: ' POSTGRES_PASSWORD; echo
    kubectl create secret generic postgres-credentials \
      --namespace bifrost \
      --from-literal=password="${POSTGRES_PASSWORD}" \
      --dry-run=client -o yaml | kubectl apply -f -
    unset POSTGRES_PASSWORD

    cat > bifrost-values.yaml <<EOF
    image:
      repository: docker.io/maximhq/bifrost
      tag: "${BIFROST_VERSION}"

    replicaCount: 1

    storage:
      mode: postgres

    postgresql:
      enabled: false
      external:
        enabled: true
        host: "${POSTGRES_HOST}"
        port: ${POSTGRES_PORT}
        user: "${POSTGRES_USER}"
        database: "${POSTGRES_DATABASE}"
        sslMode: require
        existingSecret: postgres-credentials
        passwordKey: password

    bifrost:
      encryptionKeySecret:
        name: bifrost-encryption
        key: encryption-key
    EOF
    ```
