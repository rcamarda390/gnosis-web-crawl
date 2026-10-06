---
title: "Installation"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Installation."
relates_to: ["headroom-docs-content-docs-installation-2"]
---

# Installation

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Installation.

---

## Install options

**uv tool** - you want the `headroom` CLI (`deploy`, `proxy`, `wrap`, `doctor`, `mcp`, `learn`, and the other CLI commands) installed once on your machine in an isolated app environment.

**pip** - you're writing Python, or you need the CLI, regardless of what language your app is in.

**npm** - you're writing TypeScript/Node and want inline `compress()`, SDK wrapping (`withHeadroom`), or Vercel AI SDK middleware.

## Python

Headroom requires **Python 3.10+** and is published as `headroom-ai` on PyPI.
Release wheels are built for CPython **3.10 through 3.13** on Linux
(manylinux_2_28 x86_64 / aarch64), macOS (Apple Silicon and Intel), and
Windows x86_64. The Rust extension uses the CPython stable ABI, so those wheels
are forward-compatible with newer supported CPython versions; optional
dependencies may impose their own Python/platform limits. Platforms outside
that matrix fall back to the source distribution and need a Rust/native
toolchain.

## CLI install with uv

For a host-level `headroom` command on macOS Apple Silicon or Linux, prefer
`uv tool install`. It keeps Headroom in a dedicated app environment instead of
tying it to the current project or shell Python.

```bash
uv tool install --python 3.13 "headroom-ai[all]"
headroom --version
```

On macOS with Homebrew, `python3` may point at a newer interpreter than the
current Headroom wheel set. Passing `--python 3.13` keeps installation on a
wheel-supported interpreter. If Python 3.13 is missing, install it with
Homebrew or let uv download a managed interpreter:

```bash
brew install python@3.13
uv tool install --python 3.13 "headroom-ai[all]"
```

If `headroom` is installed but your shell cannot find it, add uv's tool
directory to `PATH`:

```bash
uv tool update-shell
```

For MCP clients such as Codex that do not inherit your interactive shell
`PATH`, configure the absolute executable path returned by `command -v
headroom`:

```toml
[mcp_servers.headroom]
command = "/Users/you/.local/bin/headroom"
args = ["mcp", "serve"]
```

## Core package

```bash
pip install headroom-ai
```

The core package includes the `compress()` function, SmartCrusher, CacheAligner, and live-zone ContentRouter compression. No heavy dependencies.

> **Note:** IntelligentContext / RollingWindow (score-based history dropping) were retired in PR-B1. Headroom compresses fresh tool output and new turns only — it does not drop conversation history.

## Extras

Install only what you need, or grab everything with `[all]`:

```bash
pip install "headroom-ai[all]"
```
