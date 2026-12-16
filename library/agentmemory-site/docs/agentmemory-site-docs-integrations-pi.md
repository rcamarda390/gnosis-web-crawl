---
title: "Pi"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/pi.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Pi."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi-2.md
---

# Pi

> Source: https://www.agent-memory.dev/docs/integrations/pi.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Pi.

> Native recall, automatic capture, bundled skills, and optional full MCP tools
Pi uses a native extension for project recall, capture, and deliberate saves. The extension is included in @agentmemory/agentmemory; the memory server runs separately.

## Setup

Start AgentMemory in one terminal, then connect Pi in another:
```bash theme={"dark"}
agentmemory
```
```bash theme={"dark"}
agentmemory connect pi --with-mcp
```
The connector installs the compiled extension and 18 skills in ~/.pi/agent/agentmemory, registers the package in settings.json, and adds the full MCP toolset in mcp.json. It respects PI\_CODING\_AGENT\_DIR, preserves other packages and existing MCP entries, and backs up replaced files. Customized files require --force. Re-run connect after upgrading AgentMemory to refresh bundled runtime paths.
Restart Pi or run /reload, then /agentmemory-status. Save a distinctive fact with memory\_save and retrieve it in a new session with memory\_search, using the same project directory. Confirm /skill:remember appears. With MCP enabled, also test mcp\_\_agentmemory\_\_memory\_sessions.

## Package installation

Install the published package:
```bash theme={"dark"}
pi install npm:@agentmemory/pi
```
Or from a source checkout:
```bash theme={"dark"}
npm install
npm run plugin:pack:pi
pi install ./integrations/pi
```
This builds the compiled extension and bundled skills. Pi keeps a reference to the checkout, so keep it in place.
Use one extension installation method. Move an old ~/.pi/agent/extensions/agentmemory copy outside the extensions directory and remove explicit settings entries pointing to that copy before reconnecting; keep a backup. Before switching a connector installation to npm, remove its local path from settings.json.packages. The connector recognizes an existing global npm or local package and can add MCP without installing a second extension.

## Tools, skills, and capture

\* Native tools: memory\_health, memory\_search, and memory\_save.
\* memory\_health, /agentmemory-status, and the status bar report what the health probe actually saw (auth needed, wrong route, server error, timeout, DNS failure, or connection failure) rather than calling every failure "unreachable". /agentmemory-status also reports pending, retained, dropped, and rejected captures, and retries queued captures.
\* Bundled skills appear as /skill:, including remember, recall, recap, handoff, lessons, session history, and commit context/history. Workflows needing tools beyond native save/search require --with-mcp.
\* Full MCP tools appear under mcp\_\_agentmemory\_\_\*. Native operations use the active repository's project scope; MCP callers must pass their intended project explicitly. Project MCP overrides apply only to trusted projects.
Prompts, tool results, failures, and final replies are captured with privacy filtering before truncation. Memory tools are excluded by default. Temporary delivery failures enter a bounded local queue and retry on startup, later prompts, status checks, and every ten seconds. Explicit save/search failures are reported; automatic capture is not a replacement for deliberate saves.
Recalled content enters as reference data. Completed compaction refreshes memory context before the next model call. The extension starts this refresh when Pi emits its session\_compact event. If another extension cancels or replaces compaction and Pi does not emit that event, the refresh does not run for that compaction. Capture and the memory tools are not affected. /reload flushes capture without ending the active session; quit, new, resume, and fork close the previous session. Requests and shutdown waits are bounded.
