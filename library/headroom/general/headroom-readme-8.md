---
title: "headroom README: When to use · when to skip (cont. 2)"
category: general
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use headroom README: When to use · when to skip (cont. 2)."
relates_to:
  - by-subject/headroom/general/headroom-readme.md
  - by-subject/headroom/general/headroom-readme-7.md
  - by-subject/headroom/general/headroom-readme-9.md
---

# headroom README

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/README.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use headroom README: When to use · when to skip (cont. 2).

## When to use · when to skip (cont. 2)

- CLI/tool slices — headroom/providers/claude, copilot, codex, grok, openclaw
- Provider runtime slices — headroom/providers/claude, gemini, with shared backend dispatch in headroom/providers/registry.py
- wrap.py, client.py, cli/proxy.py and proxy/server.py delegate env shaping, API target normalisation, backend selection and transport dispatch

</details>

## Install

```bash
uv tool install --python 3.13 "headroom-ai[all]"  # CLI, isolated app env
pip install "headroom-ai[all]"                    # CLI/proxy feature set
npm install headroom-ai                           # TypeScript SDK (library only)
docker pull ghcr.io/headroomlabs-ai/headroom:latest
```

[all] includes the CLI/proxy feature set, including image support, without PyTorch-backed dependencies.
Add [ml], [memory], [evals], or [voice] separately for those features;
their PyTorch dependency can install CUDA runtime packages on Linux.

Granular extras: [proxy], [mcp], [ml] (Kompress-v2-base), [code],
[memory], [vector] (optional HNSW backend — needs a C++ toolchain),
[relevance], [image], [lean] (torch-free proxy dependency profile; [sandbox] is a deprecated alias), [agno], [langchain], [evals], [voice], and
[pytorch-mps] (Apple-GPU memory-embedder offload — set
HEADROOM_EMBEDDER_RUNTIME=pytorch_mps). Requires Python 3.11+.

> [all] covers the core stack but not the framework adapters. Install those
> separately: pip install "headroom-ai[langchain]", and likewise [agno],
> [strands], [anyllm], [bedrock].

→ [Installation guide](https://docs.headroomlabs.ai/docs/installation) — Docker
tags, persistent service, PowerShell, devcontainers.

<details>
<summary><b>uv, pipx, and MCP clients that don't inherit your PATH</b></summary>

Prefer uv tool install for the CLI so the command lives in an isolated app
environment. On macOS, pass --python 3.13 if your default python3 is newer
than the current wheel set:

```bash
brew install python@3.13  # if 3.13 is not already available
uv tool install --python 3.13 "headroom-ai[all]"
uv tool update-shell      # if ~/.local/bin is not on PATH
headroom --version
```

Codex and other MCP clients often cannot inherit an interactive shell PATH.
Configure the absolute path returned by command -v headroom:

```toml
[mcp_servers.headroom]
command = "/Users/you/.local/bin/headroom"
args = ["mcp", "serve"]
```
