---
title: "Proxy Server: Production deployment"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Production deployment."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-26.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Production deployment.

## Production deployment

### gunicorn

```bash
pip install gunicorn

gunicorn "headroom.proxy.server:create_app()" \
  --workers 4 \
  --bind 0.0.0.0:8787 \
  --worker-class uvicorn.workers.UvicornWorker
# Callers must send `Authorization: Bearer replace-with-a-secret` or
# `X-Headroom-Proxy-Token: replace-with-a-secret`.
```

headroom.proxy.server has no module-level app object — it exposes a create_app(config: ProxyConfig | None = None) -> FastAPI factory, so gunicorn's import string must call it.

### Docker

```dockerfile
FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends build-essential \
    && pip install "headroom-ai[proxy]" \
    && apt-get purge -y build-essential && apt-get autoremove -y \
    && rm -rf /var/lib/apt/lists/*
EXPOSE 8787
CMD ["headroom", "proxy", "--host", "0.0.0.0", "--port", "8787"]
```

Run this image with an explicit token and a deliberate publication choice:

```bash
docker run --rm -p 127.0.0.1:8787:8787 \
  -e HEADROOM_PROXY_TOKEN='replace-with-a-secret' \
  headroom-proxy
```

Callers must send Authorization: Bearer replace-with-a-secret or
X-Headroom-Proxy-Token: replace-with-a-secret. For network access, replace
the host-side 127.0.0.1 with an intentional public address and keep the
token configured.

Build dependencies

build-essential is required at install time because headroom-ai includes hnswlib, a C++ extension compiled from source. It is removed after installation to keep the image slim.
