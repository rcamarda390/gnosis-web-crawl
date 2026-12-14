---
title: "Building Dynamically Linked Bifrost Binary: Option A: Alpine Linux (musl libc) (cont. 1)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/building-dynamic-binary.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Building Dynamically Linked Bifrost Binary: Option A: Alpine Linux (musl libc) (cont. 1)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-building-dynamic-binary.md
  - by-subject/bifrost/plugins/bifrost-plugins-building-dynamic-binary-3.md
---

# Building Dynamically Linked Bifrost Binary

> Source: https://docs.getbifrost.ai/plugins/building-dynamic-binary.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Building Dynamically Linked Bifrost Binary: Option A: Alpine Linux (musl libc) (cont. 1).

## Option A: Alpine Linux (musl libc) (cont. 1)

> [accordion] Complete Dockerfile for Alpine (musl libc)
>
> ```dockerfile theme={null}
> # --- UI Build Stage: Build the React + Vite frontend ---
> FROM node:25-alpine3.23 AS ui-builder
> WORKDIR /app
>
> # Copy UI package files and install dependencies
> COPY ui/package*.json ./
> RUN npm ci
>
> # Copy UI source code
> COPY ui/ ./
>
> # Build UI (skip the copy-build step)
> RUN npm run build-enterprise
>
> # --- Go Build Stage: Compile the Go binary ---
> FROM golang:1.27.4-alpine3.24 AS builder
> WORKDIR /app
>
> # Install dependencies including gcc for CGO and sqlite
> RUN apk add --no-cache gcc musl-dev sqlite-dev
>
> # Set environment for CGO-enabled build (required for go-sqlite3 and plugins)
> ENV CGO_ENABLED=1 GOOS=linux
>
> COPY transports/go.mod transports/go.sum ./
> RUN go mod download
>
> # Copy source code and dependencies
> COPY transports/ ./
>
> COPY --from=ui-builder /app/out ./bifrost-http/ui
>
> # Build the binary with CGO enabled for DYNAMIC LINKING
> ENV GOWORK=off
> ARG VERSION=unknown
> RUN go build \
>     -ldflags="-w -s -X main.Version=v${VERSION}" \
>     -a -trimpath \
>     -o /app/main \
>     ./bifrost-http
>
> # Verify build succeeded
> RUN test -f /app/main || (echo "Build failed" && exit 1)
>
> # --- Runtime Stage: Minimal runtime image ---
> FROM alpine:3.23
> WORKDIR /app
>
> # Install runtime dependencies for CGO-enabled dynamic binary
> # musl: C standard library (required for CGO binaries)
> # libgcc: GCC runtime library
> # ca-certificates: For HTTPS connections
> # wget: For healthcheck
> RUN apk add --no-cache musl libgcc ca-certificates wget
>
> # Create data directory and set up user
> COPY --from=builder /app/main .
> COPY --from=builder /app/docker-entrypoint.sh .
>
> # Getting arguments
> ARG ARG_APP_PORT=8080
> ARG ARG_APP_HOST=0.0.0.0
> ARG ARG_LOG_LEVEL=info
> ARG ARG_LOG_STYLE=json
> ARG ARG_APP_DIR=/app/data
>
> # Environment variables with defaults (can be overridden at runtime)
> ENV APP_PORT=$ARG_APP_PORT \

## Option A: Alpine Linux (musl libc) (cont. 2)

>     APP_HOST=$ARG_APP_HOST \
>     LOG_LEVEL=$ARG_LOG_LEVEL \
>     LOG_STYLE=$ARG_LOG_STYLE \
>     APP_DIR=$ARG_APP_DIR
>
> RUN mkdir -p "$APP_DIR/logs" && \
>     adduser -D -s /bin/sh appuser && \
>     chown -R appuser:appuser /app && \
>     { [ "$APP_DIR" = "/app" ] || [ "${APP_DIR#/app/}" != "$APP_DIR" ] || chown -R appuser:appuser "$APP_DIR"; } && \
>     chmod +x /app/docker-entrypoint.sh
> USER appuser
>
> # Declare volume for data persistence
> VOLUME ["${APP_DIR}"]
> EXPOSE $APP_PORT
>
> # Health check for container status monitoring
> HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
>     CMD wget --no-verbose --tries=1 --spider http://127.0.0.1:${APP_PORT}/metrics || exit 1
>
> # Use entrypoint script that handles volume permissions and argument processing
> ENTRYPOINT ["/app/docker-entrypoint.sh"]
> CMD ["/app/main"]
> ```

Key changes from static build:

* Line 40-44: Removed -extldflags '-static' and -tags "sqlite_static"
* Removed UPX compression step (optional, but simpler)
* Runtime uses musl libc from Alpine base image

Build and run:

```bash theme={null}
# Build the image
docker build -f transports/Dockerfile -t bifrost:dynamic-alpine .

# Run the container
docker run -p 8080:8080 -v ./plugins:/app/data/plugins bifrost:dynamic-alpine
```

## Option B: Debian (glibc)

Use this for Debian/Ubuntu-based deployments or when deploying to glibc-based systems.
