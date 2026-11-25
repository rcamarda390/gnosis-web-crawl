---
title: "Setting up the repository: Environment Variables"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/setting-up-repo.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setting up the repository: Environment Variables."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-setting-up-repo.md
  - by-subject/bifrost/contributing/bifrost-contributing-setting-up-repo-2.md
  - by-subject/bifrost/contributing/bifrost-contributing-setting-up-repo-4.md
---

# Setting up the repository

> Source: https://docs.getbifrost.ai/contributing/setting-up-repo.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setting up the repository: Environment Variables.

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

* [Request Flow](by-subject/bifrost/architecture/bifrost-architecture-core-request-flow.md) - How requests flow through the system from transport to provider and back
* [Concurrency](by-subject/bifrost/architecture/bifrost-architecture-core-concurrency.md) - Worker pools and threading model
* [MCP Integration](by-subject/bifrost/architecture/bifrost-architecture-core-mcp.md) - Model Context Protocol implementation
* [Plugin System](by-subject/bifrost/architecture/bifrost-architecture-core-plugins.md) - How plugins extend core functionality

### Framework Layer

* [What is Framework](by-subject/bifrost/architecture/bifrost-architecture-framework-what-is-framework.md) - Shared storage and utilities overview
* [Config Store](by-subject/bifrost/architecture/bifrost-architecture-framework-config-store.md) - Configuration persistence patterns
* [Log Store](by-subject/bifrost/architecture/bifrost-architecture-framework-log-store.md) - Request logging and analytics
* [Vector Store](by-subject/bifrost/architecture/bifrost-architecture-framework-vector-store.md) - Semantic search and caching

### Plugins & Transports

* [Plugin Architecture](by-subject/bifrost/architecture/bifrost-architecture-core-plugins.md) - Plugin development patterns and execution model
* [Transport Layer](https://docs.getbifrost.ai/architecture/transports/in-memory-store) - HTTP and other transport implementations

> [!NOTE]
>
> Reading the architecture documentation will help you understand where to make changes and how different components interact.

## Development Workflow

### 1. Start Development Environment

```bash theme={null}
make dev
```

### 2. Make Your Changes

* Core changes: Edit files in core/
* API changes: Edit files in transports/bifrost-http/
* UI changes: Edit files in ui/
* Plugin changes: Edit files in plugins/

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
make docker-image
```
