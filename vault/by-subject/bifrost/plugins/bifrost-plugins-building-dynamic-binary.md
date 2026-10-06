---
title: "Building Dynamically Linked Bifrost Binary"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/building-dynamic-binary.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Building Dynamically Linked Bifrost Binary."
relates_to: ["bifrost-plugins-building-dynamic-binary-2"]
---

# Building Dynamically Linked Bifrost Binary

> Source: https://docs.getbifrost.ai/plugins/building-dynamic-binary.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Building Dynamically Linked Bifrost Binary.

> Learn how to build a dynamically linked Bifrost binary required for custom plugin support

## Why Dynamic Linking?

Go's plugin system requires **dynamic linking** to load `.so` files at runtime. By default, Bifrost builds are **statically linked** for maximum portability across Linux distributions - they bundle all dependencies including the C standard library (libc). However, statically linked binaries **cannot load Go plugins**.

To use custom plugins with Bifrost, you must build a dynamically linked binary that links against the system's libc at runtime.

<Warning>
  Dynamic plugins only work on **Linux** and **macOS** (Darwin). Windows is not supported by Go's plugin system.
</Warning>

## Static vs Dynamic Builds

### Static Builds (Default)

Bifrost's default build configuration creates statically linked binaries:

```bash theme={null}
go build \
  -ldflags="-w -s -extldflags '-static' -X main.Version=v1.3.30" \
  -tags "sqlite_static" \
  -o bifrost-http
```

**Characteristics:**

* ✅ Portable across all Linux distributions (musl, glibc, etc.)
* ✅ No external dependencies required at runtime
* ✅ Smaller deployment surface area
* ❌ **Cannot load Go plugins**

**Use static builds when:** You don't need custom plugins and want maximum portability.

### Dynamic Builds (For Plugins)

To enable plugin support, build without static linking flags:

```bash theme={null}
go build \
  -ldflags="-w -s -X main.Version=v1.3.30" \
  -o bifrost-http
```

**Characteristics:**

* ✅ **Can load Go plugins** (`.so` files)
* ✅ Slightly faster compilation
* ⚠️ Must match the target system's libc (musl vs glibc)
* ⚠️ Less portable across different Linux distributions

**Use dynamic builds when:** You need custom plugin support.

## Building with Makefile

The easiest way to build a dynamic binary is using the `DYNAMIC=1` flag with the Makefile:

### Local Build

```bash theme={null}
# Build dynamically linked binary for your current platform
make build DYNAMIC=1

# With version tag
make build DYNAMIC=1 VERSION=1.3.30
```

This creates `tmp/bifrost-http` as a dynamically linked binary.

### Cross-Compilation

```bash theme={null}
# Build for Linux AMD64 (uses Docker if cross-compiling)
make build DYNAMIC=1 GOOS=linux GOARCH=amd64

# Build for Linux ARM64
make build DYNAMIC=1 GOOS=linux GOARCH=arm64
```

### How It Works

The `DYNAMIC=1` flag automatically:

* ✅ Removes `-extldflags "-static"` from ldflags
* ✅ Removes `-tags "sqlite_static"` build tag
* ✅ Keeps `CGO_ENABLED=1` (required for SQLite and plugins)
* ✅ Uses Docker for cross-compilation when needed

## Building with Docker

For containerized deployments, you'll need to modify the Dockerfile. Here are two complete examples based on your target environment's libc.

## Option A: Alpine Linux (musl libc)

Use this for Alpine-based deployments or when you want minimal image size.
