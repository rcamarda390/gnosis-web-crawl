---
title: "Deployment: Reverse proxy"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/deployment.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Deployment: Reverse proxy."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-deployment.md
---

# Deployment

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/deployment.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Deployment: Reverse proxy.

## Reverse proxy

### Nginx

```nginx
upstream gnosis {
  server 127.0.0.1:8000;
  keepalive 8;
}

server {
  listen 443 ssl http2;
  server_name docs.example.com;

  # … your TLS config …

  location /health {
    proxy_pass http://gnosis;
  }

  # MCP streamable-http endpoint (long-lived)
  location /mcp {
    proxy_pass http://gnosis;
    proxy_http_version 1.1;
    proxy_set_header Connection "";
    proxy_read_timeout 3600;  # long-lived streams
    proxy_buffering off;
  }

  # REST endpoints
  location /api/ {
    proxy_pass http://gnosis;
    proxy_http_version 1.1;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
  }
}
```

### Caddy

```caddyfile
docs.example.com {
  reverse_proxy 127.0.0.1:8000 {
    transport http {
      keepalive 30s
      response_header_timeout 1h  # for /mcp
    }
  }
}
```

### Cloudflare Tunnel (zero-config TLS)

```bash
cloudflared tunnel create gnosis
cloudflared tunnel route dns gnosis docs.example.com
cloudflared tunnel --url http://127.0.0.1:8000 run gnosis
```

Or write a proper ~/.cloudflared/config.yml and run as a systemd unit.

## Security checklist

- [ ] Bind loopback unless you have a reverse proxy:
  GNOSIS_MCP_HOST=127.0.0.1.
- [ ] Set GNOSIS_MCP_API_KEY for any non-loopback exposure. 32+ random
  bytes: python -c 'import secrets; print(secrets.token_urlsafe(32))'.
- [ ] GNOSIS_MCP_WRITABLE=false unless clients need it (defaults to
  false).
- [ ] CORS — don't set GNOSIS_MCP_CORS_ORIGINS=* on production;
  list the exact origins you trust.
- [ ] Restrict webhook targets — keep GNOSIS_MCP_WEBHOOK_ALLOW_PRIVATE
  at false unless you need loopback callbacks.
- [ ] Put a reverse proxy in front for TLS; the server itself is plain
  HTTP by design (so any TLS story works).
- [ ] Rate-limit at the proxy, not the app. We don't ship a rate
  limiter because Nginx / Cloudflare do a better job.
- [ ] Rotate GNOSIS_MCP_API_KEY periodically — systemd
  EnvironmentFile makes this a single-file change + restart.
- [ ] Pin a specific image tag in prod. latest bites you on upgrade
  day.

## Observability

The server logs to stdout with structured lines. Forward with your usual
stack (journald → Loki, Docker logs → Datadog, etc.).

Health: GET /health returns JSON with status, version, docs,
chunks, backend. Use it for:

- Kubernetes readiness / liveness probes.
- Cloudflare / Uptime-Robot / Healthchecks.io pings.
- Alerting pipelines — probe every 60 s, alert if status != "ok" or
  response time > 1 s.

Access log is stored in the database (search_access_log table) and
feeds the get_context tool. Prune with
gnosis-mcp cleanup --days 30 on a weekly cron.

### Metrics

gnosis-mcp does not ship a /metrics Prometheus endpoint in 0.10.x. Planned
for post-1.0. If you need metrics now, scrape /health for doc count
trends and instrument your reverse proxy for HTTP metrics.

## Upgrading

```bash
pip install --upgrade gnosis-mcp
gnosis-mcp init-db      # idempotent — creates any new tables/indexes
gnosis-mcp check        # sanity
systemctl restart gnosis-mcp
```

Minor-version bumps may add schema. init-db is always safe to re-run.

For pre-0.10 upgrades, run gnosis-mcp fix-link-types once to migrate
git-history link types to the new taxonomy.

## See also

- [Configuration reference](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md) — every env var.
- [REST API reference](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-rest-api.md) — what endpoints you're proxying.
- [Troubleshooting](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-troubleshooting.md) — when it breaks.
