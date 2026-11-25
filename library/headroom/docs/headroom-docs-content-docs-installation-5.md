---
title: "Installation: Troubleshooting"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Installation: Troubleshooting."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-installation.md
  - by-subject/headroom/docs/headroom-docs-content-docs-installation-4.md
---

# Installation

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Installation: Troubleshooting.

## Troubleshooting

These are common issues faced during initial setup and how to resolve them.

### Python version error

This project requires Python 3.10+.

Check your version:

```bash
python3 --version
```

If needed (Mac with Homebrew):

```bash
brew install python@3.13
```

### Editable install fails (pip install -e)

Upgrade pip to the latest version:

```bash
python3 -m pip install --upgrade pip
```

### Missing cargo (Rust error)

Some tests require Rust tooling.

The recommended way to install rust is using rustup. You can find the official installation instructions [here](https://rust-lang.org/tools/install/).

## Dashboard

Headroom serves a live savings dashboard while the proxy is running. Open it with:

```bash
headroom dashboard            # opens the running proxy's dashboard in your browser
headroom dashboard --no-open  # just print the URL
```

With no --port, headroom dashboard, headroom inspect and the runtime probe used by
headroom learn auto-detect the port of the most recently started live wrap session before
falling back to 8787. This matters because
headroom wrap ... does not always land on 8787 — a Copilot-subscription session
takes a dedicated port, and any wrap falls forward to the next free port when 8787
is busy, so a session can be serving on 8788 while 8787 is stale or empty.

Pass --port (or set HEADROOM_PORT) to target a specific proxy explicitly; an
explicit value always wins over auto-detection. headroom doctor keeps the requested
port and reports a live proxy found elsewhere, including one associated with a wrap
session marker, so you can rerun it with the suggested --port.

If nothing is listening on the resolved port, the command prints a warning
instead of silently opening a dead page.

## Next steps

Quickstart

Proxy Server

Configuration

Vercel AI SDK
