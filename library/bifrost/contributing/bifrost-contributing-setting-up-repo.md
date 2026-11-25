---
title: "Setting up the repository"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/setting-up-repo.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setting up the repository."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-setting-up-repo-2.md
---

# Setting up the repository

> Source: https://docs.getbifrost.ai/contributing/setting-up-repo.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setting up the repository.

> Complete guide to setting up the Bifrost repository for local development.

This guide walks you through setting up the Bifrost repository for local development, from prerequisites to running your first development server.

## Prerequisites

Before setting up the repository, ensure you have the following tools installed:

* [Go](https://go.dev/doc/install) (1.27.4, the version go.work requires)
* [Node.js](https://nodejs.org/en/download) (26, pinned in the repository's .nvmrc; with [nvm](https://github.com/nvm-sh/nvm) installed, run nvm use from the repository root to select it) and npm
* [Make](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-install-make.md)
* [Docker](https://www.docker.com) (optional, for containerized development)
* [Air](https://github.com/air-verse/air?tab=readme-ov-file#installation) (for hot reloading, auto-installed by the Makefile when needed)
* [golangci-lint](https://golangci-lint.run/usage/install/) (optional, for linting)
* [goimports](https://pkg.go.dev/golang.org/x/tools/cmd/goimports) (optional, for code formatting)

> [!NOTE]
>
> gotestsum and junit-viewer are auto-installed by make commands when needed for test reporting.

## Clone the Repository

```bash theme={null}
# Clone the repository
git clone https://github.com/maximhq/bifrost.git
cd bifrost

# Verify the repository structure
ls -la
```

You should see the main directories: core/, framework/, transports/, ui/, plugins/, docs/, etc.

## Repository Structure

Bifrost uses a modular architecture with the following structure:

```
bifrost/
├── core/                # Core functionality and shared components
│   ├── providers/       # Provider-specific implementations (OpenAI, Anthropic, etc.)
│   ├── schemas/         # Interfaces and structs used throughout Bifrost
│   └── bifrost.go       # Main Bifrost implementation
├── framework/           # Framework components for common functionality
│   ├── configstore/     # Configuration storages
│   ├── logstore/        # Request logging storages
│   └── vectorstore/     # Vector storages
├── transports/          # HTTP gateway and other interface layers
│   └── bifrost-http/    # HTTP transport implementation
├── ui/                  # Web interface for HTTP gateway
├── plugins/             # First party plugins
├── docs/                # Documentation and guides
└── tests/               # Comprehensive test suites
```

The system uses a provider-agnostic approach with well-defined interfaces in core/schemas/ for easy extension to new AI providers.

Learn More About the Architecture:

* [Request Flow](by-subject/bifrost/architecture/bifrost-architecture-core-request-flow.md) - Deep dive into how requests are processed from transport to provider
* [Plugin System](by-subject/bifrost/architecture/bifrost-architecture-core-plugins.md) - How plugins extend functionality
* [Framework Components](by-subject/bifrost/architecture/bifrost-architecture-framework-what-is-framework.md) - Shared storage and utilities
* [MCP Integration](by-subject/bifrost/architecture/bifrost-architecture-core-mcp.md) - Model Context Protocol implementation

## Quick Start (Recommended)

> [!NOTE]
>
> If you're setting up the repo for the first time, you may need to build the project at least once:
>
> ```bash theme={null}
> make build LOCAL=1
> ```

The fastest way to get started is using the complete development environment:

```bash theme={null}
# Start complete development environment (UI + API with hot reload)
make dev
```

This command will:

1. Install UI dependencies automatically
2. Install Air for hot reloading
3. Set up the Go workspace with local modules
4. Start the Vite development server (port 3000)
5. Start the API server with UI proxy (port 8080)

Access the application at: [http://localhost:8080](http://localhost:8080)

> [!NOTE]
>
> The make dev command handles all setup automatically. You can skip the manual setup steps below if this works for you.

#### Alternative: Using Pulse

If you prefer [Pulse](https://github.com/Pratham-Mishra04/pulse) over Air for hot reloading, use:

```bash theme={null}
make dev-pulse
```

This runs the same development environment but uses pulse.yaml for hot reloading instead of .air.toml.
