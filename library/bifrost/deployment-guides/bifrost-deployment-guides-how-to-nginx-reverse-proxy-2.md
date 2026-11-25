---
title: "Nginx reverse proxy: Serving under a path prefix"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/how-to/nginx-reverse-proxy.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Nginx reverse proxy: Serving under a path prefix."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-nginx-reverse-proxy.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-nginx-reverse-proxy-3.md
---

# Nginx reverse proxy

> Source: https://docs.getbifrost.ai/deployment-guides/how-to/nginx-reverse-proxy.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Nginx reverse proxy: Serving under a path prefix.

## Serving under a path prefix

By default Bifrost expects to own the whole host (https://bifrost.example.com/). To serve it under a path on a shared domain, for example https://example.com/bifrost/, set the prefix on Bifrost and route that path to it in the proxy. The prefix can be any path, including nested ones such as /tools/llm-gw.

Set the prefix in one of three places. The flag and the environment variable take precedence over config.json.

> [tab] config.json
>
> ```json theme={null}
> {
>   "server": {
>     "read_buffer_size": 65536,
>     "base_path": "/bifrost"
>   }
> }
> ```

> [tab] Environment / flag
>
> ```bash theme={null}
> # Docker
> docker run -p 8080:8080 -e BIFROST_BASE_PATH=/bifrost maximhq/bifrost
>
> # NPX
> npx -y @maximhq/bifrost -base-path /bifrost
> ```

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   server:
>     basePath: "/bifrost"
>
> ingress:
>   enabled: true
>   className: nginx
>   hosts:
>     - host: example.com
>       paths:
>         - path: /bifrost
>           pathType: Prefix
> ```

What the prefix changes:

* The dashboard is served at https://example.com/bifrost/, and its pages, API calls, WebSocket connection and static assets all use the prefix.
* Every API and inference route is reachable under the prefix: https://example.com/bifrost/v1/chat/completions, https://example.com/bifrost/openai/v1/.... Point SDK base URLs there.
* Server-generated URLs carry the prefix when Bifrost derives them from the request: OAuth callback URLs for MCP servers, OAuth redirects back to the dashboard, and resumable upload URLs. If you set an explicit public URL such as client.mcp_external_client_url, include the prefix in it yourself.

Requests are accepted with or without the prefix, so both NGINX styles work:

## Serving under a path prefix (cont. 1)

```nginx theme={null}
# Forward the prefix unchanged (no trailing slash on proxy_pass)
location /bifrost/ {
    proxy_pass http://bifrost_backend;
    # ...same proxy_set_header and streaming settings as above
}

# Or strip it (trailing slash on proxy_pass); Bifrost still builds prefixed URLs
location /bifrost/ {
    proxy_pass http://bifrost_backend/;
    # ...same proxy_set_header and streaming settings as above
}
```

Because unprefixed paths keep working, container health checks and Kubernetes probes can stay on /health.

> [!WARNING]
>
> The first segment of the prefix must not be one Bifrost already uses, either for its own routes, such as /api, /v1, /openai, /anthropic, /workspace or /health, or for the dashboard's files, such as /assets or /images. Bifrost refuses to start with a prefix like that, because requests to it would be ambiguous.

> [!NOTE]
>
> OAuth 2.0 discovery for an issuer with a path lives at the host root, for example https://example.com/.well-known/oauth-authorization-server/bifrost (RFC 8414). If you use Bifrost as an OAuth authorization server for MCP clients, set issuer_url to the prefixed URL and route /.well-known/ on the host to Bifrost as well.

## Verify the proxy path

```bash theme={null}
# Docker Compose: render final config and validate syntax
docker compose config

# Kubernetes: validate ingress manifest locally
kubectl apply --dry-run=client -f ingress.yaml
```

```bash theme={null}
# Health check through reverse proxy
curl -i http://bifrost.example.com/health

# Streaming check through NGINX
curl -N http://bifrost.example.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4o-mini",
    "stream": true,
    "messages": [{"role": "user", "content": "test stream"}]
  }'
```

If streaming responses arrive in delayed bursts, confirm buffering is disabled in NGINX or Ingress annotations.

## Related guides

* [Helm quick start](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm.md)
* [Helm values reference](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-values.md)
* [Multinode deployment](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-multinode.md)
