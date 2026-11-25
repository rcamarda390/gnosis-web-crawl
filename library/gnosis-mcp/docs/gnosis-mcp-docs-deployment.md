---
title: "Deployment"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/deployment.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Deployment."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-deployment-2.md
---

# Deployment

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/deployment.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Deployment.

Running gnosis-mcp in production. Three common shapes:

1. Local stdio — one server per editor session. Default. No deployment.
2. Shared HTTP — one server, many clients (agent teams, CI, remote).
3. Public REST — expose the HTTP mirror behind a reverse proxy.

This page covers 2 and 3.

## Prerequisites

- Python 3.11+ (or Docker).
- A database: SQLite (zero-setup) or Postgres with pgvector (scales).
- For HTTPS deployment: a reverse proxy (Nginx, Caddy, Cloudflare Tunnel).

## Docker

A minimal production image. Embed provider is local ONNX; backend is
Postgres. Build your own Dockerfile or compose something like:

```dockerfile
FROM python:3.12-slim AS base
WORKDIR /app

RUN pip install --no-cache-dir \
    "gnosis-mcp[embeddings,postgres,web]"

ENV GNOSIS_MCP_HOST=0.0.0.0 \
    GNOSIS_MCP_PORT=8000 \
    GNOSIS_MCP_EMBED_PROVIDER=local \
    GNOSIS_MCP_ACCESS_LOG=true

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health').read()" || exit 1

CMD ["gnosis-mcp", "serve", "--transport", "streamable-http", "--rest"]
```

### docker-compose.yaml

```yaml
services:
  db:
    image: pgvector/pgvector:pg15
    environment:
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: gnosis
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD", "pg_isready", "-U", "postgres"]
      interval: 5s

  gnosis:
    build: .
    depends_on:
      db:
        condition: service_healthy
    environment:
      GNOSIS_MCP_DATABASE_URL: postgresql://postgres:${POSTGRES_PASSWORD}@db:5432/gnosis
      GNOSIS_MCP_API_KEY: ${GNOSIS_MCP_API_KEY}
      GNOSIS_MCP_WRITABLE: "true"
    ports: ["127.0.0.1:8000:8000"]
    restart: unless-stopped

volumes:
  pgdata:
```

First boot:

```bash
docker compose up -d db
docker compose run --rm gnosis gnosis-mcp init-db
docker compose run --rm -v $PWD/docs:/mnt/docs gnosis \
  gnosis-mcp ingest /mnt/docs --embed
docker compose up -d gnosis
```

### Mounting the SQLite DB (SQLite-only deployments)

```yaml
services:
  gnosis:
    image: ghcr.io/nicholasglazer/gnosis-mcp:latest
    volumes:
      - gnosis-data:/root/.local/share/gnosis-mcp
      - ./docs:/mnt/docs:ro
    environment:
      GNOSIS_MCP_EMBED_PROVIDER: local
    command: >
      gnosis-mcp serve --transport streamable-http --rest
      --watch /mnt/docs
volumes:
  gnosis-data:
```

## systemd

For bare-metal servers without Docker.

/etc/systemd/system/gnosis-mcp.service:

```ini
[Unit]
Description=gnosis-mcp documentation server
After=network-online.target postgresql.service
Wants=network-online.target

[Service]
Type=exec
User=gnosis
Group=gnosis
WorkingDirectory=/var/lib/gnosis-mcp
EnvironmentFile=/etc/gnosis-mcp/env
ExecStart=/usr/bin/gnosis-mcp serve --transport streamable-http --rest
Restart=on-failure
RestartSec=5
RuntimeMaxSec=1w
NoNewPrivileges=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/lib/gnosis-mcp

[Install]
WantedBy=multi-user.target
```

/etc/gnosis-mcp/env (mode 0600, owned by gnosis):

```env
GNOSIS_MCP_DATABASE_URL=postgresql://gnosis:REDACTED@localhost:5432/gnosis
GNOSIS_MCP_API_KEY=REDACTED
GNOSIS_MCP_HOST=127.0.0.1
GNOSIS_MCP_PORT=8000
GNOSIS_MCP_EMBED_PROVIDER=local
GNOSIS_MCP_WRITABLE=true
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now gnosis-mcp
sudo systemctl status gnosis-mcp
journalctl -u gnosis-mcp -f
```
