---
title: "Setting Up: What Just Happened?"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/setting-up.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Setting Up: What Just Happened?."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-3.md
---

# Setting Up

> Source: https://docs.getbifrost.ai/quickstart/gateway/setting-up.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Setting Up: What Just Happened?.

## What Just Happened?

1. Zero Configuration Start: Bifrost launched without any config files - everything can be configured through the Web UI or API
2. OpenAI-Compatible API: All Bifrost APIs follow OpenAI request/response format for seamless integration
3. Unified API Endpoint: /v1/chat/completions works with any provider (OpenAI, Anthropic, Bedrock, etc.)
4. Provider Resolution: openai/gpt-4o-mini tells Bifrost to use OpenAI's GPT-4o Mini model. You can also use bare model names like gpt-4o-mini, Bifrost will automatically resolve the provider via the [Model Catalog](by-subject/bifrost/providers/bifrost-providers-provider-routing.md)
5. Automatic Routing: Bifrost handles authentication, rate limiting, and request routing automatically

## Protect the Dashboard

A fresh Bifrost instance has no password. Anyone who can reach the port can open the dashboard and the admin API. Add a password before you expose Bifrost beyond your own machine.

Running Bifrost without a password is allowed. But the moment you create the first admin account, a setup token is required. You pick the value and set it before you start Bifrost. If no setup token is set, Bifrost rejects the request to create the admin account.

```bash theme={null}
# Generate a random token and keep it somewhere safe
export BIFROST_SETUP_TOKEN=$(openssl rand -hex 32)

# NPX
npx -y @maximhq/bifrost

# Docker
docker run -p 8080:8080 -v $(pwd)/data:/app/data -e BIFROST_SETUP_TOKEN maximhq/bifrost
```

Then, in the dashboard:

1. Go to Workspace → Config → Security
2. Turn on Password protect the dashboard
3. Enter an admin username and password
4. Paste your token into the Setup token field and save

> [!NOTE]
>
> The token is only checked when the first admin account is created. Bifrost never stores it or writes it to logs, and it stops mattering once the account exists. If you forgot to set it, stop Bifrost and start it again with BIFROST_SETUP_TOKEN set. You can also set setup_token in config.json. See [Setting up auth](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth.md) for the full steps.

## Configuration Modes

Bifrost has two user-facing configuration modes:

| Mode | When to use it | Behavior |
| - | - | - |
| Web UI / database | You want to manage configuration from the dashboard or management API | Bifrost stores configuration in SQLite or PostgreSQL. If config.json is also present, it seeds or reconciles the database at startup. |
| File-only config.json | You want declarative, restart-based configuration with no config database | Bifrost loads configuration from the file at startup. Config-backed UI/API edits are unavailable and file changes require restart. |

> [!NOTE]
>
> Omitting config_store does not mean file-only mode. If config.json exists and config_store is omitted, Bifrost creates the default SQLite config store and treats the file as DB-backed startup configuration. Set config_store.enabled: false only when the file should be the only configuration source.

How DB-backed config.json interacts with database state:

* Entities defined in config.json are stored with a
  content-based hash on first load.
* Changes made later through the UI or API are persisted to the
  database and survive pod restarts, scale-ups, and redeployments.
* Re-applying the same
  config.json does not overwrite those database changes, because the content hash is unchanged. If
  you edit an entity directly in config.json, its hash changes and the file-based definition
  overwrites the database copy.
* Set source_of_truth: "config.json" only when explicitly present file sections should replace
  matching DB state on startup. Missing sections leave DB rows untouched; present empty sections can
  prune matching DB rows.

For the full reconciliation rules, see [Source of Truth & Reconciliation](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md).

## Mode 1: Web UI / Database Configuration

Configuration via UI

When the UI is available:

* No config.json file exists (Bifrost auto-creates SQLite database)
* config.json exists with config_store omitted or enabled
