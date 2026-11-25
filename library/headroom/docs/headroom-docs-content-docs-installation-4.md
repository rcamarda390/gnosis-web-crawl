---
title: "Installation: Docker"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Installation: Docker."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-installation.md
  - by-subject/headroom/docs/headroom-docs-content-docs-installation-3.md
  - by-subject/headroom/docs/headroom-docs-content-docs-installation-5.md
---

# Installation

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Installation: Docker.

## Docker

Pre-built images are published to GitHub Container Registry on every release.

```bash
docker pull ghcr.io/headroomlabs-ai/headroom:latest
docker run --rm -p 127.0.0.1:8787:8787 \
  ghcr.io/headroomlabs-ai/headroom:latest --host 0.0.0.0
```

Running Headroom without installing Python or Node?

If you want a host headroom CLI that keeps Headroom itself inside a container — with mounted state, a one-line installer, and a persistent Docker lifecycle — see [Docker-Native Install](https://github.com/docs/docker-install).

### Image tags

| Tag | Extras | Base image | Description |
|---|---|---|---|
| latest | proxy,bedrock,redis | Debian slim | Default image, runs as non-root |
| <version> | proxy,bedrock,redis | Debian slim | Pinned release, same default variant |
| nonroot | proxy,bedrock,redis | Debian slim | Explicit non-root variant |
| code | proxy,code,bedrock,redis | Debian slim | Includes tree-sitter for code compression |
| code-nonroot | proxy,code,bedrock,redis | Debian slim | Code compression, non-root |
| slim | proxy,bedrock,redis | Distroless | Minimal image, no shell |
| slim-nonroot | proxy,bedrock,redis | Distroless | Minimal, non-root |
| code-slim | proxy,code,bedrock,redis | Distroless | Code compression, minimal |
| code-slim-nonroot | proxy,code,bedrock,redis | Distroless | Code compression, minimal, non-root |

### Build from source

Use Docker Bake for multi-variant builds:

```bash
# List all targets
docker buildx bake --list targets

# Build the default runtime image
docker buildx bake runtime-default

# Build a specific variant with custom registry
docker buildx bake runtime-code-slim-nonroot \
  --set '*.tags=my-registry/headroom:code-slim-nonroot'
```

## Environment variables

These variables configure Headroom at runtime. Set them in your shell, .env file, or container environment.

### LLM provider keys

| Variable | Description |
|---|---|
| OPENAI_API_KEY | OpenAI API key (used when proxying to OpenAI) |
| ANTHROPIC_API_KEY | Anthropic API key (used when proxying to Anthropic) |
| AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY | AWS credentials for Bedrock backend |
| GOOGLE_APPLICATION_CREDENTIALS | Google Cloud credentials for Vertex AI backend |
| VERTEXAI_PROJECT | GCP project id for the Vertex AI backend (LiteLLM-specific — distinct from GOOGLE_CLOUD_PROJECT; set it explicitly to avoid silently billing your ADC default quota project) |
| VERTEXAI_LOCATION | GCP region for the Vertex AI backend (LiteLLM-specific — distinct from GOOGLE_CLOUD_LOCATION) |

The Vertex AI backend also requires google-cloud-aiplatform>=1.38, which ships
in the [vertex] extra (pip install "headroom-ai[proxy,vertex]") rather than
[proxy], since it adds roughly 175 MB and only that backend needs it. The
proxy refuses to start if the backend is selected without it. Vertex's native
passthrough routes need neither the extra nor the backend flag — see
[Google Vertex AI](https://github.com/docs/proxy#google-vertex-ai) for setup details.

### Proxy configuration

| Variable | Default | Description |
|---|---|---|
| HEADROOM_PORT | 8787 | Port the proxy listens on |
| HEADROOM_HOST | 127.0.0.1 | Host the proxy binds to |
| HEADROOM_MODE | cache | Default optimization mode: token or cache |
| HEADROOM_TELEMETRY | off | Set to on for local-only usage stats (nothing is sent externally) |
| HEADROOM_REQUEST_TIMEOUT | 300 | Request timeout in seconds |

### TypeScript SDK

| Variable | Default | Description |
|---|---|---|
| HEADROOM_BASE_URL | http://localhost:8787 | Proxy URL for the TypeScript SDK |
| HEADROOM_API_KEY | _(none)_ | API key if the proxy requires auth |
