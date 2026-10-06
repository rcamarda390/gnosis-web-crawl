---
title: "Setting up the repository: Environment Variables"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/setting-up-repo.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Setting up the repository: Environment Variables."
relates_to: ["bifrost-contributing-setting-up-repo", "bifrost-contributing-setting-up-repo-2", "bifrost-contributing-setting-up-repo-4"]
---

# Setting up the repository

> Source: https://docs.getbifrost.ai/contributing/setting-up-repo.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Setting up the repository: Environment Variables.

## Environment Variables

You can customize the development environment with these variables:

```bash theme={null}
# Server configuration
HOST=localhost                    # Server host (default: localhost)
PORT=8080                        # Server port (default: 8080)

# Logging
LOG_STYLE=json                   # Logger format: json|pretty (default: json)
LOG_LEVEL=info                   # Logger level: debug|info|warn|error (default: info)

# Prometheus
PROMETHEUS_LABELS="env=dev"      # Labels for Prometheus metrics

# App directory
APP_DIR=                         # App data directory (empty by default, /app/data recommended for containers)

# Build configuration
VERSION=dev-build                # Build version (default: dev-build)
LOCAL=                           # Use local go.work for builds (e.g., make build LOCAL=1)
```

Example with custom settings:

```bash theme={null}
PORT=3001 LOG_STYLE=pretty LOG_LEVEL=debug APP_DIR=/app/data make dev
```

## Understanding Bifrost Architecture

Before diving into development, it's helpful to understand how Bifrost works internally. The architecture documentation provides detailed insights into:

### Core Components

* **[Request Flow](/architecture/core/request-flow)** - How requests flow through the system from transport to provider and back
* **[Concurrency](/architecture/core/concurrency)** - Worker pools and threading model
* **[MCP Integration](/architecture/core/mcp)** - Model Context Protocol implementation
* **[Plugin System](/architecture/core/plugins)** - How plugins extend core functionality

### Framework Layer

* **[What is Framework](/architecture/framework/what-is-framework)** - Shared storage and utilities overview
* **[Config Store](/architecture/framework/config-store)** - Configuration persistence patterns
* **[Log Store](/architecture/framework/log-store)** - Request logging and analytics
* **[Vector Store](/architecture/framework/vector-store)** - Semantic search and caching

### Plugins & Transports

* **[Plugin Architecture](/architecture/core/plugins)** - Plugin development patterns and execution model
* **[Transport Layer](/architecture/transports/in-memory-store)** - HTTP and other transport implementations

<Note>Reading the architecture documentation will help you understand where to make changes and how different components interact.</Note>

## Development Workflow

### 1. Start Development Environment

```bash theme={null}
make dev
```

### 2. Make Your Changes

* **Core changes**: Edit files in `core/`
* **API changes**: Edit files in `transports/bifrost-http/`
* **UI changes**: Edit files in `ui/`
* **Plugin changes**: Edit files in `plugins/`

### 3. Test Your Changes

```bash theme={null}
# Run all tests
make test-all

# Run specific provider tests
make test-core PROVIDER=openai

# Run specific test case (TESTCASE must be a slash-delimited nested path matching the test hierarchy)
make test-core PROVIDER=elevenlabs TESTCASE=SpeechSynthesisStreamAdvanced/MultipleVoices_Streaming/StreamingVoice_echo

# Run HTTP transport tests
make test

# Run plugin tests
make test-plugins

# View test reports (after running tests)
open test-reports/index.html
```

### 4. Verify Code Quality

```bash theme={null}
# Format code
make fmt

# Run linter
make lint
```

### 5. Build for Production

```bash theme={null}
# Build everything
make build

# Or build Docker image
make build-docker-image
```
