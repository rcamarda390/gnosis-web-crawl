---
title: "Amazon Elastic Kubernetes Service: Step 2: Create secrets and Helm values (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/eks.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Amazon Elastic Kubernetes Service: Step 2: Create secrets and Helm values (cont. 1)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-eks.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-eks-3.md
---

# Amazon Elastic Kubernetes Service

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/eks.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Elastic Kubernetes Service: Step 2: Create secrets and Helm values (cont. 1).

## Step 2: Create secrets and Helm values (cont. 1)

> [tab] PostgreSQL
>
> ```bash theme={null}
> export POSTGRES_HOST='<POSTGRES_HOST>'
> export POSTGRES_PORT='5432'
> export POSTGRES_USER='<POSTGRES_USER>'
> export POSTGRES_DATABASE='<POSTGRES_DATABASE>'
>
> read -r -s -p 'PostgreSQL password: ' POSTGRES_PASSWORD; echo
> kubectl create secret generic postgres-credentials \
>   --namespace bifrost \
>   --from-literal=password="${POSTGRES_PASSWORD}" \
>   --dry-run=client -o yaml | kubectl apply -f -
> unset POSTGRES_PASSWORD
>
> cat > bifrost-values.yaml <<EOF
> image:
>   repository: docker.io/maximhq/bifrost
>   tag: "${BIFROST_VERSION}"
>
> replicaCount: 1
>
> storage:
>   mode: postgres
>
> postgresql:
>   enabled: false
>   external:
>     enabled: true
>     host: "${POSTGRES_HOST}"
>     port: ${POSTGRES_PORT}
>     user: "${POSTGRES_USER}"
>     database: "${POSTGRES_DATABASE}"
>     sslMode: require
>     existingSecret: postgres-credentials
>     passwordKey: password
>
> bifrost:
>   encryptionKeySecret:
>     name: bifrost-encryption
>     key: encryption-key
> EOF
> ```
>
> This configuration uses PostgreSQL for both Bifrost stores. It does not create a Bifrost SQLite PVC. Enterprise customers should replace the image settings with the private image coordinates supplied by Maxim before continuing.
>
> Amazon RDS or Aurora PostgreSQL is one AWS-hosted option. The database may instead be operated by the customer or another provider as long as the cluster can reach it.
>
> Verify connectivity from the cluster before installing Bifrost:
>
> ```bash theme={null}
> kubectl run postgres-check --namespace bifrost \
>   --image=postgres:16-alpine --restart=Never \
>   --env="PGHOST=${POSTGRES_HOST}" --env="PGPORT=${POSTGRES_PORT}" \
>   --env="PGDATABASE=${POSTGRES_DATABASE}" --env="PGUSER=${POSTGRES_USER}" \
>   --env="PGSSLMODE=require" \
>   --command -- sleep 3600
>
> kubectl wait --namespace bifrost --for=condition=Ready pod/postgres-check --timeout=2m

## Step 2: Create secrets and Helm values (cont. 2)

> kubectl exec --namespace bifrost -it postgres-check -- psql \
>   -c "SHOW server_version;" \
>   -c "SHOW server_encoding;"
> kubectl delete pod --namespace bifrost postgres-check
> ```
>
> Enter the PostgreSQL password when psql prompts. A successful connection confirms DNS, TCP, TLS, and database authentication from the pod network. Confirm that server_version reports PostgreSQL 16 or later and server_encoding reports UTF8.

> [tab] SQLite (OSS only)
>
> This option is available only for OSS Bifrost. Use SQLite for a single replica and select a StorageClass backed by the EBS CSI driver or another CSI implementation that provides a ReadWriteOnce volume.
>
> ```bash theme={null}
> kubectl get storageclass
>
> cat > bifrost-values.yaml <<EOF
> image:
>   repository: docker.io/maximhq/bifrost
>   tag: "${BIFROST_VERSION}"
>
> replicaCount: 1
>
> storage:
>   mode: sqlite
>   persistence:
>     enabled: true
>     accessMode: ReadWriteOnce
>     size: 10Gi
>     storageClass: "<STORAGE_CLASS>"
>
> bifrost:
>   encryptionKeySecret:
>     name: bifrost-encryption
>     key: encryption-key
> EOF
> ```
>
> Replace <STORAGE_CLASS> with a class returned by kubectl get storageclass. This creates persistent /app/data storage for the OSS SQLite deployment. PostgreSQL is not required for this OSS option.

## Step 3: Install Bifrost

```bash theme={null}
helm repo add bifrost https://maximhq.github.io/bifrost/helm-charts
helm repo update

helm upgrade --install bifrost bifrost/bifrost \
  --namespace bifrost \
  --values bifrost-values.yaml \
  --atomic \
  --timeout 15m
```
