---
title: "Security Model: Governed knobs"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Security Model: Governed knobs."
relates_to: ["headroom-docs-content-docs-security-model", "headroom-docs-content-docs-security-model-7"]
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Security Model: Governed knobs.

## Governed knobs

Two further environment variables are worth an explicit policy decision.
(`HEADROOM_BEACON` is the third, covered under [The beacon](#the-beacon-is-on-by-default).)

A note on where "the environment" comes from: `settings.json` is applied to the process
environment at startup with `setdefault`, so for any knob in the settings registry the
effective value may come from that file rather than from your shell. None of the three
knobs in this section are in that registry, but a fleet policy asserted purely by
inspecting exported environment variables is incomplete for the ones that are — see
[The settings store](#the-settings-store).

**`HEADROOM_TLS_STRICT=0`** relaxes certificate validation so Headroom can operate
behind a corporate TLS-inspecting proxy. It is narrowly scoped — it clears only the
RFC 5280 strict flag and does not disable verification wholesale — but it is still a
loosening of transport security and should be set deliberately rather than habitually.
See the README for details on scope and platform behavior.

**`HEADROOM_UPDATE_CHECK=off`** disables the daily PyPI version check. Recommended for
managed fleets, where upgrades should be driven by your own release process.

Neither is reachable through the admin endpoint or the settings routes; both are read
from the process environment only.

## What `wrap` changes on your machine

`headroom wrap` makes persistent modifications to your development environment: it
injects configuration into agent config files, may edit `CLAUDE.md` / `AGENTS.md`, and
can install MCP servers. `headroom unwrap` reverses the wrapping.

A full teardown currently spans several commands and is tracked in
[#748](https://github.com/headroomlabs-ai/headroom/issues/748), which also proposes a
consolidated `headroom uninstall`. Until that lands, treat wrapping as a change to
inventory on managed machines.
