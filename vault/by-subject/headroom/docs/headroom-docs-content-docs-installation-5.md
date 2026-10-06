---
title: "Installation: Dashboard"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Installation: Dashboard."
relates_to: ["headroom-docs-content-docs-installation", "headroom-docs-content-docs-installation-4"]
---

# Installation

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/installation.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Installation: Dashboard.

## Dashboard

Headroom serves a live savings dashboard while the proxy is running. Open it with:

```bash
headroom dashboard            # opens http://localhost:8787/dashboard in your browser
headroom dashboard --no-open  # just print the URL
```

Or browse to `http://localhost:8787/dashboard` directly (use `--port` / `HEADROOM_PORT` if you
run the proxy on a different port).

## Next steps

<Cards>
  <Card title="Quickstart" href="/docs/quickstart" />
  <Card title="Proxy Server" href="/docs/proxy" />
  <Card title="Configuration" href="/docs/configuration" />
  <Card title="Vercel AI SDK" href="/docs/vercel-ai-sdk" />
</Cards>
