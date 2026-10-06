---
title: "Google Cloud Run"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/cloud-run.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Cloud Run."
relates_to: ["bifrost-deployment-guides-platforms-cloud-run-2"]
---

# Google Cloud Run

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/cloud-run.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Cloud Run.

> Deploy the Bifrost container on Google Cloud Run

Cloud Run can run a Bifrost HTTP gateway. This page shows how to configure its container port, external storage, health check, and scaling behavior.

<Note>
  **Support level: Preview.** The repository has Terraform resources with mocked provider tests, but no continuously exercised live Cloud Run deployment.
</Note>

## Compatibility summary

| Deployment model | Compatibility | Reason |
| - | - | - |
| Disposable one-instance evaluation | **Compatible** | The writable in-memory filesystem is enough until the instance is replaced. |
| Durable one-instance PostgreSQL 16+ | **Preview** | External stores survive replacement; live qualification is still required. |
| SQLite | **Not supported for Enterprise; not durable on the default filesystem for OSS** | Enterprise does not support SQLite, and Cloud Run filesystem writes do not survive instance termination. |
| OSS DB-managed multiple instances | **Not supported** | OSS processes do not synchronize live DB-backed configuration. |
| Enterprise mesh clustering | **Not supported by Cloud Run services** | Instances do not provide the stable peer ingress and multiple inbound cluster protocols required by mesh mode. |
| Enterprise broker clustering | **Potentially compatible; qualify release** | Gateway nodes need only outbound broker connectivity, but the Enterprise broker and platform timeout behavior require release-specific validation. |

Cloud Run supports `linux/amd64` for a multi-architecture image, matching the Bifrost release manifest.

## Deploy Bifrost

This path stores both Bifrost stores in PostgreSQL 16 or later. It mounts `config.json` from Secret Manager outside `/app/data`, copies it into the writable application directory, and starts one Cloud Run instance.

Cloud Run's normal writable filesystem is ephemeral, so it cannot provide durable SQLite storage. Enterprise does not support SQLite on any filesystem. Use PostgreSQL 16 or later for configuration and logs that must survive revision or instance replacement.

## Step 1: Set the deployment values

```bash theme={null}
export GCP_PROJECT='<GCP_PROJECT_ID>'
export GCP_REGION='<GCP_REGION>'
export BIFROST_VERSION='<BIFROST_VERSION>'
export CLOUD_RUN_SA='<CLOUD_RUN_SERVICE_ACCOUNT_EMAIL>'

gcloud auth login
gcloud config set project "$GCP_PROJECT"
gcloud services enable run.googleapis.com secretmanager.googleapis.com
```

## Step 2: Create `config.json` and its secret

```bash theme={null}
cat > config.json <<'JSON'
{
  "$schema": "https://www.getbifrost.ai/schema",
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY",
  "config_store": {
    "enabled": true,
    "type": "postgres",
    "config": {"host": "env.PG_HOST", "port": "5432", "user": "env.PG_USER", "password": "env.PG_PASSWORD", "db_name": "env.PG_DATABASE", "ssl_mode": "require"}
  },
  "logs_store": {
    "enabled": true,
    "type": "postgres",
    "config": {"host": "env.PG_HOST", "port": "5432", "user": "env.PG_USER", "password": "env.PG_PASSWORD", "db_name": "env.PG_DATABASE", "ssl_mode": "require"}
  }
}
JSON

gcloud secrets create bifrost-config --data-file=config.json
```

If `bifrost-config` already exists, add a version with `gcloud secrets versions add bifrost-config --data-file=config.json`.
