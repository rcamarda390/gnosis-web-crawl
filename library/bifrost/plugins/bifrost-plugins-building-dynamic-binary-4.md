---
title: "Building Dynamically Linked Bifrost Binary: Why This Matters"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/building-dynamic-binary.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Building Dynamically Linked Bifrost Binary: Why This Matters."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-building-dynamic-binary.md
  - by-subject/bifrost/plugins/bifrost-plugins-building-dynamic-binary-3.md
  - by-subject/bifrost/plugins/bifrost-plugins-building-dynamic-binary-5.md
---

# Building Dynamically Linked Bifrost Binary

> Source: https://docs.getbifrost.ai/plugins/building-dynamic-binary.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Building Dynamically Linked Bifrost Binary: Why This Matters.

## Why This Matters

When you build a dynamic binary:

```bash theme={null}
# Built on Alpine (musl)
$ ldd bifrost-http
        linux-vdso.so.1
        libc.musl-x86_64.so.1 => /lib/ld-musl-x86_64.so.1

# Built on Debian (glibc)
$ ldd bifrost-http
        linux-vdso.so.1
        libc.so.6 => /lib/x86_64-linux-gnu/libc.so.6
```

The binary is linked to a specific libc implementation. If you try to run it on a system with a different libc, you'll get errors like:

```
error while loading shared libraries: libc.musl-x86_64.so.1: cannot open shared object file
```

## Choosing Your Build Environment

Decision Matrix:

| Target Deployment | Build With | Dockerfile Base |
| - | - | - |
| Alpine containers | musl | golang:1.27.4-alpine3.24 |
| Debian/Ubuntu containers | glibc | golang:1.27.4-bookworm |
| Ubuntu/Debian servers | glibc | golang:1.27.4-bookworm |
| RHEL/CentOS servers | glibc | Native build or glibc container |
| Kubernetes (Alpine) | musl | golang:1.27.4-alpine3.24 |
| Kubernetes (Debian) | glibc | golang:1.27.4-bookworm |

Simple rule: Build with the same base OS family as your deployment target.

## Building Plugins

Plugins must be built with the exact same environment as your Bifrost binary:

```bash theme={null}
# If Bifrost was built with Alpine/musl
docker run --rm \
  -v "$PWD:/work" \
  -w /work \
  golang:1.27.4-alpine3.24 \
  sh -c "apk add --no-cache gcc musl-dev && \
         go build -buildmode=plugin -o myplugin.so main.go"

# If Bifrost was built with Debian/glibc
docker run --rm \
  -v "$PWD:/work" \
  -w /work \
  golang:1.27.4-bookworm \
  sh -c "apt-get update && apt-get install -y gcc && \
         go build -buildmode=plugin -o myplugin.so main.go"
```

See the [hello-world plugin Makefile](https://github.com/maximhq/bifrost/blob/main/examples/plugins/hello-world/Makefile) for a complete example.

## Verification

### Verify Dynamic Linking

After building, check that your binary is dynamically linked:

```bash theme={null}
# Check binary dependencies
ldd tmp/bifrost-http

# Expected output (musl):
linux-vdso.so.1
libc.musl-x86_64.so.1 => /lib/ld-musl-x86_64.so.1

# Expected output (glibc):
linux-vdso.so.1
libc.so.6 => /lib/x86_64-linux-gnu/libc.so.6
libpthread.so.0 => /lib/x86_64-linux-gnu/libpthread.so.0
```

If you see statically linked, the binary will not load plugins.

### Verify Plugin Compatibility

Test that your plugin loads successfully:

```bash theme={null}
# Start Bifrost with your plugin configured
./tmp/bifrost-http -config config.json

# Check logs for plugin initialization
# Should see: "Plugin loaded successfully: your-plugin-name"
```

## Go Version Requirement

Bifrost is built with Go 1.27.4. Your plugin must be compiled with the exact same Go version to ensure compatibility.

```bash theme={null}
# Check your Go version
go version
# Should output: go version go1.27.4 ...

# If you need to install Go 1.27.4
# Visit: https://go.dev/dl/
```
