---
title: "OpenCode: Troubleshooting"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/opencode.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use OpenCode: Troubleshooting."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-opencode.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-opencode-2.md
---

# OpenCode

> Source: https://www.agent-memory.dev/docs/integrations/opencode.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenCode: Troubleshooting.

## Troubleshooting

> [accordion] Sessions appear but no context is injected
>
> Injection runs through experimental.chat.system.transform on OpenCode 1.x and ctx.session.hook("context") on 2.x. Confirm the plugin file exists at ~/.config/opencode/plugins/agentmemory-capture.ts, which OpenCode loads automatically with nothing to register. If you instead kept the file elsewhere, confirm it is listed under the plugin (1.x) or plugins (2.x) key with a path relative to the config directory, and not also left in the auto-loaded directory, which would double-register it. Restart OpenCode after any plugin edit; plugins load at startup.

> [accordion] Sessions stay active, then become abandoned
>
> This is expected. The plugin closes a memory session only when OpenCode deletes the session (session.deleted). A session that you do not delete stays active. After 24 hours without activity, the hourly sweep marks it abandoned. Nothing is lost: the plugin already requests a summary each time a run finishes, and an abandoned session keeps its observations. See [Session status](by-subject/agentmemory-site/docs/agentmemory-site-docs-how-it-works.md).

> [accordion] Connection refused on port 3111
>
> The agentmemory server is not running. Start it with npx @agentmemory/agentmemory and re-run the prompt; the plugin fails open, so the session continues without capture until the server is reachable.

> [accordion] No captures sent to a remote http\:// server
>
> With AGENTMEMORY_SECRET set and a non-loopback http:// URL, the capture plugin logs a notice once and sends nothing instead of transmitting the bearer token in clear text. Use an https:// URL or a loopback tunnel; see [Security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).

Adapter source: src/cli/connect/opencode.ts. Plugin: plugin/opencode/agentmemory-capture.ts, full hook table in plugin/opencode/README.md.
