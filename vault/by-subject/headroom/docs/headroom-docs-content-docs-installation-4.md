---
title: "Installation: Docker"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Installation: Docker."
relates_to: ["headroom-docs-content-docs-installation", "headroom-docs-content-docs-installation-3", "headroom-docs-content-docs-installation-5"]
---

# Installation

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Installation: Docker.

## Docker

Pre-built images are published to GitHub Container Registry on every release.

```bash
docker pull ghcr.io/headroomlabs-ai/headroom:latest
docker run --rm -p 127.0.0.1:8787:8787 \
  ghcr.io/headroomlabs-ai/headroom:latest --host 0.0.0.0
```

<Callout type="info" title="Running Headroom without installing Python or Node?">
If you want a host `headroom` CLI that keeps Headroom itself inside a container — with mounted state, a one-line installer, and a persistent Docker lifecycle — see [Docker-Native Install](/docs/docker-install).
</Callout>

### Image tags

| Tag | Extras | Base image | Description |
|---|---|---|---|
| `latest` | `proxy,bedrock` | Debian slim | Default image, runs as non-root |
| `<version>` | `proxy,bedrock` | Debian slim | Pinned release, same default variant |
| `nonroot` | `proxy,bedrock` | Debian slim | Explicit non-root variant |
| `code` | `proxy,code,bedrock` | Debian slim | Includes tree-sitter for code compression |
| `code-nonroot` | `proxy,code,bedrock` | Debian slim | Code compression, non-root |
| `slim` | `proxy,bedrock` | Distroless | Minimal image, no shell |
| `slim-nonroot` | `proxy,bedrock` | Distroless | Minimal, non-root |
| `code-slim` | `proxy,code,bedrock` | Distroless | Code compression, minimal |
| `code-slim-nonroot` | `proxy,code,bedrock` | Distroless | Code compression, minimal, non-root |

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

These variables configure Headroom at runtime. Set them in your shell, `.env` file, or container environment.

### LLM provider keys

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | OpenAI API key (used when proxying to OpenAI) |
| `ANTHROPIC_API_KEY` | Anthropic API key (used when proxying to Anthropic) |
| `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` | AWS credentials for Bedrock backend |
| `GOOGLE_APPLICATION_CREDENTIALS` | Google Cloud credentials for Vertex AI backend |
| `VERTEXAI_PROJECT` | GCP project id for the Vertex AI backend (LiteLLM-specific — distinct from `GOOGLE_CLOUD_PROJECT`; set it explicitly to avoid silently billing your ADC default quota project) |
| `VERTEXAI_LOCATION` | GCP region for the Vertex AI backend (LiteLLM-specific — distinct from `GOOGLE_CLOUD_LOCATION`) |

The Vertex AI backend also requires `google-cloud-aiplatform>=1.38`, which is not
included in any extra or Docker image — see
[Google Vertex AI](/docs/proxy#google-vertex-ai) for setup details.

### Proxy configuration

| Variable | Default | Description |
|---|---|---|
| `HEADROOM_PORT` | `8787` | Port the proxy listens on |
| `HEADROOM_HOST` | `127.0.0.1` | Host the proxy binds to |
| `HEADROOM_MODE` | `cache` | Default optimization mode: `token` or `cache` |
| `HEADROOM_TELEMETRY` | `off` | Set to `on` for local-only usage stats (nothing is sent externally) |
| `HEADROOM_REQUEST_TIMEOUT` | `300` | Request timeout in seconds |

### TypeScript SDK

| Variable | Default | Description |
|---|---|---|
| `HEADROOM_BASE_URL` | `http://localhost:8787` | Proxy URL for the TypeScript SDK |
| `HEADROOM_API_KEY` | _(none)_ | API key if the proxy requires auth |

## Troubleshooting

These are common issues faced during initial setup and how to resolve them.

### Python version error

This project requires **Python 3.10+**.

Check your version:

```bash
python3 --version
```

If needed (Mac with Homebrew):

```bash
brew install python@3.13
```

### Editable install fails (`pip install -e`)

Upgrade pip to the latest version:

```bash
python3 -m pip install --upgrade pip
```

### Missing `cargo` (Rust error)

Some tests require Rust tooling.

The recommended way to install rust is using `rustup`. You can find the official installation instructions [here](https://rust-lang.org/tools/install/).
