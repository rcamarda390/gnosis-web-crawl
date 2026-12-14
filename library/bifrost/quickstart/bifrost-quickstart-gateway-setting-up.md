---
title: "Setting Up"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/setting-up.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Setting Up."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-2.md
---

# Setting Up

> Source: https://docs.getbifrost.ai/quickstart/gateway/setting-up.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Setting Up.

> Get Bifrost running as an HTTP API gateway in 30 seconds with zero configuration. Perfect for any programming language.

Bifrost Gateway Installation

## 30-Second Setup

Get Bifrost running as a blazing-fast HTTP API gateway with zero configuration. Connect to any AI provider (OpenAI, Anthropic, Bedrock, and more) through a unified API that follows OpenAI request/response format.

## 1. Choose Your Setup Method

Both options work perfectly - choose what fits your workflow:

#### NPX Binary

<video width="100%" controls>
  <source src="https://github.com/maximhq/bifrost/raw/refs/heads/main/docs/media/run-npx.mp4" type="video/mp4" />

  Your browser does not support the video tag.
</video>

```bash theme={null}
# Install and run locally
npx -y @maximhq/bifrost

# Install a specific version
npx -y @maximhq/bifrost --transport-version v2.4.0
```

#### Docker

```bash theme={null}
# Pull and run Bifrost HTTP API
docker pull maximhq/bifrost
docker run -p 8080:8080 maximhq/bifrost

# Pull a specific version
docker pull maximhq/bifrost:v2.4.0
docker pull maximhq/bifrost:v2.4.0-amd64
docker pull maximhq/bifrost:v2.4.0-arm64
```

For Data Persistence

```bash theme={null}
# For configuration persistence across restarts
docker run -p 8080:8080 -v $(pwd)/data:/app/data maximhq/bifrost
```

> [!WARNING]
>
> These unversioned commands are for local evaluation. For a hosted or production deployment, pin an image version, enable authentication (the first admin account needs a setup token) and TLS, and choose durable storage using the [deployment support matrix](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-overview.md).

## 2. Configuration Flags

| Flag | Default | NPX | Docker | Description |
| - | - | - | - | - |
| port | 8080 | -port 8080 | -e APP_PORT=8080 -p 8080:8080 | HTTP server port |
| host | localhost | -host 0.0.0.0 | -e APP_HOST=0.0.0.0 | Host to bind server to |
| log-level | info | -log-level info | -e LOG_LEVEL=info | Log level (debug, info, warn, error) |
| log-style | json | -log-style json | -e LOG_STYLE=json | Log style (pretty, json) |

Understanding App Directory

The -app-dir flag determines where Bifrost stores all its data:

```bash theme={null}
# Specify custom directory
npx -y @maximhq/bifrost -app-dir ./my-bifrost-data

# If not specified, creates in your OS config directory:
# • Linux/macOS: ~/.config/bifrost
# • Windows: %APPDATA%\bifrost
```

What's stored in app-dir:

* config.json - Configuration file (optional)
* config.db - SQLite database for UI configuration
* logs.db - Request logs database

Note: When using Bifrost via Docker, the volume you mount will be used as the app-dir.

## 3. Open the Web Interface

Navigate to [http://localhost:8080](http://localhost:8080) in your browser:

```bash theme={null}
# macOS
open http://localhost:8080

# Linux
xdg-open http://localhost:8080

# Windows
start http://localhost:8080
```

🖥️ The Web UI provides:

* Visual provider setup - Add API keys with clicks, not code
* Real-time configuration - Changes apply immediately
* Live monitoring - Request logs, metrics, and analytics
* Governance management - Virtual keys, usage budgets, and more

## 4. Test Your First API Call

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello, Bifrost!"}]
  }'
```

🎉 That's it! Bifrost is running and ready to route AI requests.
