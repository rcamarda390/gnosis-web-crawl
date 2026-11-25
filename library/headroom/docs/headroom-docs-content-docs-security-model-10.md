---
title: "Security Model: What wrap changes on your machine"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Security Model: What wrap changes on your machine."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-9.md
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Security Model: What wrap changes on your machine.

## What wrap changes on your machine

headroom wrap makes persistent modifications to your development environment: it
injects configuration into agent config files, may edit CLAUDE.md / AGENTS.md, and
can install MCP servers. headroom unwrap reverses the wrapping.

A full teardown currently spans several commands and is tracked in
[#748](https://github.com/headroomlabs-ai/headroom/issues/748), which also proposes a
consolidated headroom uninstall. Until that lands, treat wrapping as a change to
inventory on managed machines.
