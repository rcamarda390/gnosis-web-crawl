---
title: "Setting Up: Mode 1: Web UI / Database Configuration"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/setting-up.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Setting Up: Mode 1: Web UI / Database Configuration."
relates_to: ["bifrost-quickstart-gateway-setting-up", "bifrost-quickstart-gateway-setting-up-2", "bifrost-quickstart-gateway-setting-up-4"]
---

# Setting Up

> Source: https://docs.getbifrost.ai/quickstart/gateway/setting-up.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Setting Up: Mode 1: Web UI / Database Configuration.

## Mode 1: Web UI / Database Configuration

<img src="https://mintcdn.com/bifrost/QhwzFTmnYXQflIop/media/ui-config.png?fit=max&auto=format&n=QhwzFTmnYXQflIop&q=85&s=a5a6b541a908b8d90d0984886befdc03" alt="Configuration via UI" width="3454" height="2240" data-path="media/ui-config.png" />

**When the UI is available:**

* No `config.json` file exists (Bifrost auto-creates SQLite database)
* `config.json` exists with `config_store` omitted or enabled

## Optional: DB-backed config.json

<Note>You can view entire config schema [here](https://www.getbifrost.ai/schema)</Note>

**When to use:** Bootstrap from file, then keep runtime UI/API configuration available.

Create `config.json` in your app directory:

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "client": {
    "drop_excess_requests": false
  },
  "providers": {
    "openai": {
      "keys": [
        {
          "name": "openai-key-1",
          "value": "env.OPENAI_API_KEY",
          "models": ["gpt-4o-mini", "gpt-4o"],
          "weight": 1.0
        }
      ]
    }
  },
  "config_store": {
    "enabled": true,
    "type": "sqlite",
    "config": {
      "path": "./config.db"
    }
  }
}
```

**With `config_store` omitted or enabled:**

* **UI is enabled** - full real-time configuration via web interface
* **Database check** - Bifrost reconciles `config.json` against the config store using a content-based hash per entity
  * **Empty DB**: Bootstraps database with `config.json` settings, then uses DB for runtime reads
  * **Existing DB**: Compares each entity's file hash to the stored `ConfigHash`. In default split mode, unchanged file-backed entities keep the DB copy so UI/API edits are preserved. If you edit that entity in `config.json`, the file definition overwrites the DB copy for that entity.
* **Persistent storage** - all changes saved to database immediately

## Mode 2: File-only config.json

**When to use:** Advanced setups, GitOps workflows, or when UI is not needed.

Set `config_store.enabled` to `false` when `config.json` should be the only configuration source:

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "providers": {
    "openai": {
      "keys": [
        {
          "name": "openai-key-1",
          "value": "env.OPENAI_API_KEY",
          "models": ["gpt-4o-mini", "gpt-4o"],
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

* **Config UI/API edits are unavailable** - no config store is initialized
* **Read-only file** - Bifrost never modifies `config.json`
* **Memory-only config** - settings are loaded into memory at startup
* **Restart required** - changes to `config.json` apply after restart

**The Three Stores Explained:**

* **Config Store**: Stores provider configs, API keys, MCP settings - Required for UI functionality
* **Logs Store**: Stores request logs shown in UI - Optional, can be disabled
* **Vector Store**: Used for semantic caching - Optional, can be disabled
