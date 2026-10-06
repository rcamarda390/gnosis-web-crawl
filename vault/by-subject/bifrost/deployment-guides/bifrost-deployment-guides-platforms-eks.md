---
title: "Amazon Elastic Kubernetes Service"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/eks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Amazon Elastic Kubernetes Service."
relates_to: ["bifrost-deployment-guides-platforms-eks-2"]
---

# Amazon Elastic Kubernetes Service

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/eks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Amazon Elastic Kubernetes Service.

> Deploy Bifrost to an existing Amazon EKS cluster

This guide deploys Bifrost to an existing EKS cluster using the Helm chart. It covers the Bifrost image, secrets, storage, database connection, service exposure, verification, and scaling.

<Note>
  The Helm configuration is validated in the repository. The complete guide is not continuously exercised in a live AWS account, so test the selected values in a non-production cluster before rollout.
</Note>

## Bifrost on EKS

| Bifrost setting | EKS configuration |
| - | - |
| Container | OSS image or Enterprise image supplied by Maxim; nodes must match `linux/amd64` or `linux/arm64` |
| HTTP | `ClusterIP` Service on `8080/TCP` by default |
| Health | `GET /health` on the HTTP Service |
| SQLite persistence (OSS only) | One replica and a `ReadWriteOnce` PVC; EBS CSI driver and a usable StorageClass are platform requirements |
| PostgreSQL | PostgreSQL 16 or later reachable from the cluster; it may run inside or outside AWS |
| External access | Any compatible Gateway API, ingress, Service `LoadBalancer`, or external proxy |
| Enterprise mesh | Kubernetes pod discovery plus bidirectional `10101/TCP+UDP` and `10102/TCP` between Bifrost pods |
| Image pull | Public Docker Hub for OSS, or the Enterprise registry/mirror identity supplied for the customer through [Enterprise AWS](/deployment-guides/enterprise/aws) |

Bifrost Enterprise requires PostgreSQL 16 or later for both stores and does not support SQLite. The SQLite path below is available only for OSS deployments.

## Deploy Bifrost

The commands below use an existing EKS cluster and PostgreSQL database. Run them from Bash after replacing every value inside angle brackets.

## Step 1: Connect to EKS

```bash theme={null}
export EKS_CLUSTER='<EKS_CLUSTER_NAME>'
export AWS_REGION='<AWS_REGION>'
export BIFROST_VERSION='<BIFROST_VERSION>'
aws eks update-kubeconfig \
  --name "${EKS_CLUSTER}" \
  --region "${AWS_REGION}"

kubectl get nodes
helm version
```

Continue only after the nodes report `Ready`.

## Step 2: Create secrets and Helm values

The following commands prompt for sensitive values so they are not written into the values file:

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
