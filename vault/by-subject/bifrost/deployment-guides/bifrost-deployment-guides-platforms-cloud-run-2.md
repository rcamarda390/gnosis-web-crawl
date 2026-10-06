---
title: "Google Cloud Run: Step 3: Store credentials and deploy"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/cloud-run.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Cloud Run: Step 3: Store credentials and deploy."
relates_to: ["bifrost-deployment-guides-platforms-cloud-run"]
---

# Google Cloud Run

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/cloud-run.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Cloud Run: Step 3: Store credentials and deploy.

## Step 3: Store credentials and deploy

```bash theme={null}
read -r -s -p 'PostgreSQL password: ' PG_PASSWORD; echo
read -r -s -p 'Bifrost encryption key: ' BIFROST_ENCRYPTION_KEY; echo

printf '%s' "$PG_PASSWORD" | gcloud secrets create bifrost-pg-password --data-file=-
printf '%s' "$BIFROST_ENCRYPTION_KEY" | gcloud secrets create bifrost-encryption-key --data-file=-

for SECRET_NAME in bifrost-config bifrost-pg-password bifrost-encryption-key; do
  gcloud secrets add-iam-policy-binding "$SECRET_NAME" \
    --member="serviceAccount:${CLOUD_RUN_SA}" \
    --role='roles/secretmanager.secretAccessor'
done

gcloud run deploy bifrost \
  --image "docker.io/maximhq/bifrost:${BIFROST_VERSION}" \
  --region "$GCP_REGION" \
  --service-account "$CLOUD_RUN_SA" \
  --port 8080 \
  --memory 1Gi \
  --min-instances 1 \
  --max-instances 1 \
  --set-env-vars 'APP_HOST=0.0.0.0,APP_PORT=8080,PG_HOST=<POSTGRES_HOST>,PG_USER=<POSTGRES_USER>,PG_DATABASE=<POSTGRES_DATABASE>' \
  --set-secrets 'PG_PASSWORD=bifrost-pg-password:latest,BIFROST_ENCRYPTION_KEY=bifrost-encryption-key:latest,/var/run/bifrost-config/config.json=bifrost-config:latest' \
  --command /bin/sh \
  --args '-c,cp /var/run/bifrost-config/config.json /app/data/config.json && exec /app/docker-entrypoint.sh' \
  --no-allow-unauthenticated
```

The service account must already exist and be usable by the deployer. The database can be Cloud SQL or any reachable PostgreSQL service configured for version 16 or later.

## Step 4: Verify

```bash theme={null}
export BIFROST_URL="$(gcloud run services describe bifrost \
  --region "$GCP_REGION" --format='value(status.url)')"

curl --fail --show-error \
  -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
  "$BIFROST_URL/health"
```

## Platform requirements

* Bind `0.0.0.0` on the configured target port.
* Set a startup probe on `/health` and allow enough time for PostgreSQL migrations.
* Choose a Cloud Run request timeout that covers the intended non-streaming and streaming requests. Requests that exceed it receive a platform `504`.
* Use instance-based billing/minimum instances if required background work must receive CPU outside requests; qualify this behavior for enabled Bifrost features.
* Keep the service private until Bifrost authentication and public-access policy are configured.
* Configure egress for model providers, PostgreSQL, MCP servers, and observability destinations.

## Scaling

* Keep OSS DB-managed deployment at `max-instances=1`.
* File-only OSS replicas require identical immutable configuration on every revision and no shared SQLite state.
* Do not enable Enterprise mesh ports/discovery on Cloud Run services.
* For Enterprise broker mode, use the exact configuration and broker operational model supplied for the Enterprise release; see [Enterprise Clustering](/enterprise/clustering#broker-mode).

## Upgrade and troubleshooting

Deploy a new version as a revision, verify it, then shift traffic. Retain the prior revision for rollback; a revision rollback does not reverse database migrations.

```bash theme={null}
gcloud run services update-traffic bifrost \
  --region "$GCP_REGION" \
  --to-revisions '<PREVIOUS_REVISION>=100'
```

* Revision never becomes ready: check the port mapping, `APP_HOST`, database connectivity, migrations, and `/app/data` permissions.
* Configuration disappears: the service relied on Cloud Run's ephemeral filesystem.
* Request returns `504`: compare request duration with the configured Cloud Run timeout.
* Background behavior pauses: verify CPU allocation/billing mode for idle instances.
* Multiple OSS instances diverge: return to one instance or the file-only pattern.

Cloud Load Balancing, Cloud SQL, VPC egress, Secret Manager, custom domains, certificate management, Cloud Armor, and monitoring are optional Google Cloud implementations. Complete the [deployment verification checklist](/deployment-guides/runtime-contract#verify-the-deployment).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
