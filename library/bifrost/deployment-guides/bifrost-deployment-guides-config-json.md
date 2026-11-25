---
title: "Quick Start"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Quick Start."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-2.md
---

# Quick Start

> Source: https://docs.getbifrost.ai/deployment-guides/config-json.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start.

> Configure Bifrost using a config.json file - GitOps-friendly, no-UI deployments, and multinode OSS setups

> [!NOTE]
>
> Full schema reference: [https://www.getbifrost.ai/schema](https://www.getbifrost.ai/schema)

config.json lets you configure every aspect of Bifrost through a single declarative file. It is the right choice for GitOps workflows, CI/CD pipelines, headless deployments, and multinode OSS setups where a central configuration file is shared across all replicas.

## Configuration Sources

Bifrost stores runtime configuration in a config database by default, so settings can be edited through the Web UI or API. You can also provide a config.json file to seed or reconcile that database at startup. To run with only config.json, set config_store.enabled: false.

| Setup | When | Behaviour |
| - | - | - |
| Web UI / database | No config.json | Bifrost creates a default SQLite config store and runtime changes are saved through the UI or API |
| DB-backed config.json | config.json exists and config_store is omitted or enabled | File-backed sections seed or reconcile the config store at startup; UI/API edits remain available |
| File-only config.json | config_store.enabled is false | Config is loaded from file into memory at startup; config-backed UI/API changes are unavailable and file changes require restart |

> [!NOTE]
>
> By default, DB-backed config.json uses source_of_truth: "split": unchanged file-backed rows preserve UI/API edits, while changed file-backed rows are applied on the next startup. Use source_of_truth: "config.json" only when explicitly present file sections should replace matching DB state. See [Source of Truth & Reconciliation](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md) for the full rules, including missing-vs-empty section behavior.

## Minimal Working Example

This example uses file-only configuration for the smallest self-contained setup.

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY",
  "client": {
    "drop_excess_requests": false,
    "enable_logging": true
  },
  "providers": {
    "openai": {
      "keys": [
        {
          "name": "openai-primary",
          "value": "env.OPENAI_API_KEY",
          "models": ["*"],
          "weight": 1.0
        }
      ]
    }
  },
  "config_store": {
    "enabled": false
  }
}
```

Save this as config.json in your app directory and start Bifrost:

```bash theme={null}
# NPX
npx -y @maximhq/bifrost -app-dir ./data

# Docker
docker run -p 8080:8080 \
  -v $(pwd)/data:/app/data \
  -e OPENAI_API_KEY=sk-... \
  -e BIFROST_ENCRYPTION_KEY=your-32-byte-key \
  maximhq/bifrost
```

Make your first call:

```bash theme={null}
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

## Environment Variable References

Never put secrets directly in config.json. Use the env. prefix to reference any environment variable:

```json theme={null}
{
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY",
  "providers": {
    "openai": {
      "keys": [
        {
          "name": "primary",
          "value": "env.OPENAI_API_KEY",
          "weight": 1.0
        }
      ]
    }
  }
}
```

Set the actual values through your deployment platform - shell environment, Docker -e, Kubernetes Secrets mounted as env vars, or a .env file.

For Enterprise deployments, vault.<path> references are also supported. See [Secret Management](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-secret-management.md).

## Schema Validation

Add $schema to every config.json for IDE autocomplete and inline validation:

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema"
}
```

Editors (VS Code, JetBrains, Neovim with LSP) will show completions and flag invalid fields as you type.
