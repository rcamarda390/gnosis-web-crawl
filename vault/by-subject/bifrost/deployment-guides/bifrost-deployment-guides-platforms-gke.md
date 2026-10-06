---
title: "Google Kubernetes Engine"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/gke.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Kubernetes Engine."
relates_to: ["bifrost-deployment-guides-platforms-gke-2"]
---

# Google Kubernetes Engine

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/gke.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Kubernetes Engine.

> Deploy Bifrost to an existing Google Kubernetes Engine cluster

This guide deploys Bifrost to an existing GKE cluster using the Helm chart. It covers the Bifrost image, secrets, storage, database connection, service exposure, verification, and scaling.

<Note>
  The Helm configuration is validated in the repository. The complete guide is not continuously exercised in a live Google Cloud project, so test the selected values in a non-production cluster before rollout.
</Note>

## Bifrost on GKE

| Bifrost setting | GKE configuration |
| - | - |
| Container | OSS or supplied Enterprise image on `linux/amd64` or `linux/arm64` nodes |
| HTTP and health | `ClusterIP` Service on `8080/TCP`; `GET /health` |
| SQLite (OSS only) | One replica and a `ReadWriteOnce` Persistent Disk or another compatible CSI volume |
| PostgreSQL | PostgreSQL 16 or later reachable from the pod network, regardless of provider |
| External access | Any compatible Gateway API, ingress, Service `LoadBalancer`, mesh gateway, or proxy |
| Enterprise mesh | Kubernetes discovery and pod-to-pod `10101/TCP+UDP`, `10102/TCP` |
| Image pull | Public Docker Hub for OSS; Enterprise pull secret/identity from [Enterprise GCP](/deployment-guides/enterprise/gcp) |

Bifrost Enterprise requires PostgreSQL 16 or later for both stores and does not support SQLite. The SQLite path below is available only for OSS deployments.

## Deploy Bifrost

The commands below use an existing regional GKE cluster and PostgreSQL database. Run them from Bash after replacing every value inside angle brackets.

## Step 1: Connect to GKE

```bash theme={null}
export GCP_PROJECT='<GCP_PROJECT_ID>'
export GKE_CLUSTER='<GKE_CLUSTER_NAME>'
export GCP_REGION='<GCP_REGION>'
export BIFROST_VERSION='<BIFROST_VERSION>'
gcloud config set project "${GCP_PROJECT}"
gcloud container clusters get-credentials "${GKE_CLUSTER}" \
  --region "${GCP_REGION}" \
  --project "${GCP_PROJECT}"

kubectl get nodes
helm version
```

For a zonal cluster, replace `--region` with `--zone` and set the corresponding location.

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
