---
title: "Building Dynamically Linked Bifrost Binary: Key Package Versions"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/building-dynamic-binary.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Building Dynamically Linked Bifrost Binary: Key Package Versions."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-building-dynamic-binary.md
  - by-subject/bifrost/plugins/bifrost-plugins-building-dynamic-binary-4.md
  - by-subject/bifrost/plugins/bifrost-plugins-building-dynamic-binary-6.md
---

# Building Dynamically Linked Bifrost Binary

> Source: https://docs.getbifrost.ai/plugins/building-dynamic-binary.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Building Dynamically Linked Bifrost Binary: Key Package Versions.

## Key Package Versions

Bifrost uses the following key packages across its three main modules that may affect plugin development:

#### Transport Layer (transports/go.mod)

| Package | Version | Purpose |
| - | - | - |
| github.com/bytedance/sonic | v1.14.1 | High-performance JSON serialization |
| github.com/valyala/fasthttp | v1.67.0 | Fast HTTP server/client |
| github.com/fasthttp/router | v1.5.4 | HTTP router for fasthttp |
| github.com/fasthttp/websocket | v1.5.12 | WebSocket support |
| github.com/prometheus/client_golang | v1.23.0 | Prometheus metrics |
| gorm.io/gorm | v1.31.1 | Database ORM |

#### Core Layer (core/go.mod)

| Package | Version | Purpose |
| - | - | - |
| github.com/bytedance/sonic | v1.14.1 | High-performance JSON serialization |
| github.com/valyala/fasthttp | v1.67.0 | Fast HTTP client for providers |
| github.com/google/uuid | v1.6.0 | UUID generation |
| github.com/rs/zerolog | v1.34.0 | Zero-allocation JSON logger |
| github.com/mark3labs/mcp-go | v0.41.1 | Model Context Protocol support |
| golang.org/x/oauth2 | v0.32.0 | OAuth2 client |

#### Framework Layer (framework/go.mod)

| Package | Version | Purpose |
| - | - | - |
| github.com/redis/go-redis/v9 | v9.14.0 | Redis client for caching |
| github.com/weaviate/weaviate-go-client/v5 | v5.5.0 | Weaviate vector store client |
| github.com/mattn/go-sqlite3 | v1.14.32 | SQLite3 driver (requires CGO) |
| gorm.io/gorm | v1.31.1 | Database ORM |
| gorm.io/driver/sqlite | v1.6.0 | GORM SQLite driver |
| gorm.io/driver/postgres | v1.6.0 | GORM PostgreSQL driver |
| golang.org/x/crypto | v0.43.0 | Cryptographic functions |

> [!NOTE]
>
> If your plugin imports any of these packages, use compatible versions to avoid runtime issues. Check transports/go.mod, core/go.mod, and framework/go.mod for complete dependency lists.

## Checking Bifrost's Dependencies

To see all dependencies used by Bifrost across its three main modules:

```bash theme={null}
# View transport layer dependencies
cat transports/go.mod

# View core dependencies
cat core/go.mod

# View framework dependencies
cat framework/go.mod

# Or list all dependencies for a specific module
cd transports && go list -m all
cd ../core && go list -m all
cd ../framework && go list -m all
```

## Plugin go.mod Example

When creating a plugin, your go.mod should match Bifrost's Go version:

```go theme={null}
module github.com/example/my-plugin

go 1.27.4

require (
    github.com/maximhq/bifrost/core v1.2.38
    // Optional: Add framework for advanced features
    // github.com/maximhq/bifrost/framework v1.1.48

    // Add other dependencies as needed, matching versions from Bifrost's go.mod files
    // github.com/bytedance/sonic v1.14.1
    // github.com/rs/zerolog v1.34.0
)
```

> [!TIP]
>
> Import only the Bifrost modules you need. Most plugins only require core. Use framework if you need access to config stores, vector stores, or other framework features.
