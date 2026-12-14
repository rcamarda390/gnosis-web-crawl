---
title: "Agent Memory for local Codex: Connection and capture"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/codex-local.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Agent Memory for local Codex: Connection and capture."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-local.md
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-local-3.md
---

# Agent Memory for local Codex

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/codex-local.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Agent Memory for local Codex: Connection and capture.

## Connection and capture

The bridge runs with node scripts/plugin-bridge.mjs from the installed plugin
directory. Codex resolves its relative cwd to that directory, including paths
with spaces. No npm download occurs when the bridge starts.

Default daemon URL: http://localhost:3111. Local authentication works without
copying a secret into Codex: the bridge uses AGENTMEMORY_SECRET from the host
environment, then the secret in ~/.agentmemory/.env, then the daemon-generated
~/.agentmemory/secret. It rereads credentials for each request so a daemon
started after the bridge can connect without reinstalling the plugin.

For a custom port, supply AGENTMEMORY_URL to the MCP host and reconnect MCP.
Local credential files are read only for loopback URLs. A remote daemon requires
an explicit host AGENTMEMORY_SECRET and HTTPS when authenticated. Never put
credential values in a plugin manifest or archive.

agentmemory connect codex remains the alternative for MCP-only setup. If that
connection already exists, choose either it or the plugin's MCP connection to
avoid duplicate tools. Do not overwrite unrelated Codex configuration.

Check /hooks and trust the plugin hooks before expecting automatic capture.
Some Codex versions require agentmemory connect codex --with-hooks for global
hooks. Inspect the existing configuration first: enabling both native plugin
hooks and global copies can duplicate capture. Validate one captured event in
your host. On uninstall, remove any separately installed global hook entries or
MCP entry you no longer want; deleting the plugin does not remove your memories.

The bridge returns a visible failure if the daemon is stopped or authentication
fails. It does not save into the standalone fallback store. It does not retry
mutations automatically; a timeout can happen after a write committed, so inspect
state before retrying. Reconnect after changing the daemon's enabled tool surface.

## Connection and capture (cont. 1)

Capture hooks ship with their shared _capture.mjs dependency. During an outage,
supported hooks retain observations in the runtime's bounded local spool. Inspect
it with agentmemory capture --json. The daemon recovers its spool at startup;
use agentmemory capture --drain to request recovery while it is running. Use the same port
and data-directory settings as the hooks. This recovery applies to captured
observations; failed MCP tool writes are not queued automatically.
