---
title: "Render"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/platforms/render.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Render."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-platforms-render-2.md
---

# Render

> Source: https://docs.getbifrost.ai/deployment-guides/platforms/render.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Render.

> Deploy the Bifrost container as a Render web service

Render can run the versioned Bifrost image as a web service. The deployment below uses PostgreSQL so configuration and logs survive service replacement.

> [!NOTE]
>
> Support level: Preview. This guide is not continuously exercised against a live Render service. Render image services require linux/amd64, which is present in the Bifrost release manifest.

## Compatibility summary

| Model | Compatibility | Constraint |
| - | - | - |
| One OSS replica with Render persistent disk and SQLite | Preview | SQLite is OSS-only; the disk is single-instance and disables zero-downtime deploys. |
| One replica with external PostgreSQL 16+ | Preview | Compatible with ephemeral replacement; live qualification remains required. |
| Multiple OSS replicas with DB-managed config | Not supported | OSS processes do not synchronize in-memory configuration. |
| Enterprise mesh | Unqualified | Render web services expose one HTTP port; peer discovery and TCP+UDP cluster networking are not documented here. |

Bifrost Enterprise requires PostgreSQL 16 or later for both stores and does not support the SQLite alternative on this page.

See [Bifrost Deployment Requirements](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-runtime-contract.md) for the shared container values.

## Deploy Bifrost

Render does not provide a CLI command that fully creates an image-backed web service. The steps below minimize dashboard work and make every Bifrost value explicit.

## Step 1: Create the Bifrost configuration

```bash theme={null}
cat > config.json <<'JSON'
{
  "$schema": "https://www.getbifrost.ai/schema",
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY",
  "setup_token": "env.BIFROST_SETUP_TOKEN",
  "client": {
    "enforce_auth_on_inference": true
  },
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

base64 < config.json | tr -d '\n'
```

Copy the printed base64 value. It contains no database password; the sensitive values remain separate Render secret environment variables.

## Step 2: Create the web service

In Render, choose New → Web Service → Existing Image, then set:

| Render field | Value |
| - | - |
| Image | docker.io/maximhq/bifrost:<BIFROST_VERSION> |
| Health path | /health |
| Docker command | /bin/sh -c 'printf "%s" "$BIFROST_CONFIG_B64" \| base64 -d > /app/data/config.json && exec /app/docker-entrypoint.sh' |

## Step 3: Add environment variables and deploy

Add these values in Environment. Mark the password, encryption key, setup token, and encoded configuration as secret.

```text theme={null}
APP_HOST=0.0.0.0
APP_PORT=10000
PORT=10000
BIFROST_CONFIG_B64=<BASE64_OUTPUT_FROM_STEP_1>
PG_HOST=<POSTGRES_HOST>
PG_USER=<POSTGRES_USER>
PG_PASSWORD=<POSTGRES_PASSWORD>
PG_DATABASE=<POSTGRES_DATABASE>
BIFROST_ENCRYPTION_KEY=<STABLE_ENCRYPTION_KEY>
BIFROST_SETUP_TOKEN=<SETUP_TOKEN>
```

Deploy one instance. Render Postgres is one option; any PostgreSQL 16 or later server reachable from the service is valid. The configuration requires authentication on inference routes. Use the setup token to [create the first admin account](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth.md), then [create a virtual key](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) before sending inference traffic or sharing the public service URL with clients.

## Step 4: Verify

```bash theme={null}
curl --fail --show-error https://<RENDER_HOSTNAME>/health
```

Inspect the Render logs if the health check does not pass. Bifrost must be able to resolve and connect to the configured PostgreSQL host during startup.
