---
title: "Troubleshooting: High Latency"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Troubleshooting: High Latency."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting.md
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-5.md
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-7.md
---

# Troubleshooting

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Troubleshooting: High Latency.

## High Latency

Symptom: Requests take longer than expected.

Diagnosis:

```python
import time
import logging

logging.basicConfig(level=logging.DEBUG)

start = time.time()
response = client.chat.completions.create(...)
print(f"Total time: {time.time() - start:.2f}s")
```

Solutions:

```python
# 1. Use BM25 instead of embeddings (faster)
config = HeadroomConfig()
config.smart_crusher.relevance.tier = "bm25"

# 2. Increase threshold to skip small payloads
config.smart_crusher.min_tokens_to_crush = 500

# 3. Disable transforms you don't need
config.cache_aligner.enabled = False
# Note: the old rolling-window "drop messages from history" stage was
# retired (Phase B PR-B1); `HeadroomConfig` has no `rolling_window` field
# any more (`headroom/config.py`), so there is nothing left to disable there.
```

## pipx installs an older Headroom version

Symptom: PyPI shows a newer headroom-ai release, but pipx install or
pipx upgrade keeps an older version. A pinned install can also fail with
No matching distribution found.

Cause: pipx resolves packages inside its app virtual environment. If that
environment uses a Python version that Headroom does not publish wheels for yet,
pip may skip newer releases and choose the newest compatible build it can use.

Check the interpreter:

```bash
pipx list
```

Install with a supported Python explicitly:

```bash
pipx install --python python3.13 "headroom-ai[all]"
```

For a pinned release:

```bash
pipx install --python python3.13 "headroom-ai[all]==0.21.4"
```

If you already have Headroom installed under pipx, uninstall it first or
reinstall it with the supported interpreter.

## Docker image frozen at an old version

Symptom: headroom --version inside the running container reports an old
release (e.g. 0.27.0) no matter how recently you pulled the image.

Cause: the project moved from the chopratejas personal account to the
headroomlabs-ai org, and GHCR does not redirect packages across that move.
ghcr.io/chopratejas/headroom still exists but stopped receiving pushes at
that point, so it is permanently frozen at the last version built under the
old namespace. A HEADROOM_DOCKER_IMAGE override, an install script, or a
tutorial saved from before the move can still point there.

Pull the current image instead:

```bash
docker pull ghcr.io/headroomlabs-ai/headroom:latest
```

If you set HEADROOM_DOCKER_IMAGE yourself, check it does not still read
ghcr.io/chopratejas/headroom. See [Docker install](https://github.com/docs/docker-install)
for the current default and the available tags.

## pip install fails with C++ compilation error

Symptom: RuntimeError: Unsupported compiler -- at least C++11 support is needed!

```bash
# Linux / Debian-based (including Docker)
apt-get install -y build-essential && pip install headroom-ai

# macOS (Xcode command line tools)
xcode-select --install && pip install headroom-ai
```

For Docker, install and remove build tools in one layer:

```dockerfile
FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends build-essential \
    && pip install "headroom-ai[proxy]" \
    && apt-get purge -y build-essential && apt-get autoremove -y \
    && rm -rf /var/lib/apt/lists/*
```

## ModuleNotFoundError: No module named 'headroom'

```bash
# Check it is installed in the right environment
pip show headroom-ai

# If using virtual environment, ensure it is activated
source venv/bin/activate

# Reinstall
pip install --upgrade headroom-ai
```

## Missing optional dependency

```bash
# For proxy server
pip install "headroom-ai[proxy]"

# For embedding-based relevance scoring
pip install "headroom-ai[relevance]"

# For code compression (tree-sitter)
pip install "headroom-ai[code]"

# For everything
pip install "headroom-ai[all]"
```
