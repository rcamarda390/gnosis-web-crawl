---
title: "Docker-Native Install: Notes"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/docker-install.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Docker-Native Install: Notes."
relates_to: ["headroom-docs-content-docs-docker-install", "headroom-docs-content-docs-docker-install-2"]
---

# Docker-Native Install

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/docker-install.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Docker-Native Install: Notes.

## Notes

- Docker is the only required Headroom runtime dependency on the host.
- Wrapped tools like Claude Code, Codex CLI, Aider, and Cursor still run on the host when you use `headroom wrap ...`.
- The install scripts are idempotent: rerunning them refreshes the wrapper and image without duplicating shell profile blocks.
- For persistent service and task installs, use the Python-native `headroom install ...` workflow — see [Persistent Installs](/docs/persistent-installs).
- For Docker-native `headroom install ...`, the wrapper persists its profile manifest under `~/.headroom/deploy/<profile>/`.

## Next steps

<Cards>
  <Card title="Quickstart" href="/docs/quickstart" />
  <Card title="Proxy Server" href="/docs/proxy" />
  <Card title="Installation (pip / npm / plain Docker)" href="/docs/installation" />
</Cards>
