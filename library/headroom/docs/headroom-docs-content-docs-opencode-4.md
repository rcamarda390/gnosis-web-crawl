---
title: "OpenCode Integration: Troubleshooting"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use OpenCode Integration: Troubleshooting."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode.md
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode-3.md
---

# OpenCode Integration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use OpenCode Integration: Troubleshooting.

## Troubleshooting

OpenCode does not use the headroom provider.

Check that OPENCODE_CONFIG_CONTENT is set and contains the provider.headroom block. The wrap command prints the env vars it sets.

OpenCode 2.x traffic does not show up in Headroom.

OpenCode 2.x connects to a shared background service by default. A service that was already running when you wrapped never sees Headroom's config. headroom wrap opencode adds --standalone on 2.x so OpenCode runs a private server with that config instead. If you pass --server <url>, that server must be started with Headroom's config too. Check what OpenCode actually loaded with opencode api plugin.list --param directory="$PWD", which should list headroom.

The native plugin cannot reach Headroom.

Set HEADROOM_PROXY_URL to the running proxy URL, for example http://127.0.0.1:8787.

One provider rejects requests only while the plugin is loaded.

Some gateways validate the client on the wire and reject the proxy hop. Exclude that host with HEADROOM_OPENCODE_EXCLUDE_HOSTS=<host> (or the excludeHosts plugin option); Headroom keeps routing every other provider.

Provider not found after unwrap.

If unwrap left the provider configured, run headroom unwrap opencode again, or manually restore from ~/.config/opencode/opencode.json.headroom-backup. When there was no config file before the wrap, there is no backup to restore: unwrap removes the provider entries Headroom recorded in ~/.config/opencode/opencode.json.headroom-managed.json instead.

Proxy port conflict.

Use --port to select a specific port, or let the proxy auto-select an available one.
