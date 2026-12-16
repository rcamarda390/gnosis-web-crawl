---
title: "Oh My Pi"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/omp.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Oh My Pi."
relates_to:
---

# Oh My Pi

> Source: https://www.agent-memory.dev/docs/integrations/omp.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Oh My Pi.

> Native project recall, automatic capture, skills, and optional MCP tools

The OMP extension is included in @agentmemory/agentmemory; no separate npm package is needed.

## Setup

Start AgentMemory in a separate terminal. After launching OMP once to create its configuration directory, connect it:

```bash theme={"dark"}
agentmemory connect omp --with-mcp
```

Restart OMP, run /agentmemory-status, save a distinctive fact with memory_save, and retrieve it in a new session with memory_search. Use the same project directory in both sessions.

The connector copies the built extension and 18 skills into ~/.omp/agent/agentmemory and adds it to extensions in config.yml or the existing config.yaml. It preserves unrelated settings and comments. --dry-run previews setup; --force replaces customized managed files with a backup. Re-run connect after upgrading AgentMemory.

Use the same OMP_PROFILE (or PI_PROFILE), PI_CONFIG_DIR, and PI_CODING_AGENT_DIR when connecting and launching OMP. Named profiles use their own profiles/<name>/agent directory. Project extensions arrays override the user array, so include the installed package directory there too. --no-extensions disables the integration. Automated setup supports macOS/Linux and OMP in the same WSL environment, not native Windows.

If you previously used a checkout installation, uninstall its link first:

```bash theme={"dark"}
omp plugin uninstall agentmemory-omp-extension
agentmemory connect omp --with-mcp
```

Remove manually configured duplicate extension paths as well to avoid duplicate capture.

## Capabilities

* Project recall before prompts, delivered as reference data.
* Capture of prompts, tool results and failures, final replies, permission decisions, and retry/compaction notifications.
* Memory context during compaction and optional file context with AGENTMEMORY_INJECT_CONTEXT=1.
* Native memory_search, memory_save, memory_health, and /agentmemory-status.
* Bundled skills under /skill:<name>. Use the names shown in OMP's completion menu.

--with-mcp adds the wider memory toolset through the installed AgentMemory runtime. OMP exposes these as xd://mcp__agentmemory_<tool> devices through its write tool. Specify the intended project when needed. Other bundled skills require this connection; native save/search and capture work without it.

Existing MCP entries are preserved. Review their endpoint and tool visibility yourself. Credentials are read at runtime rather than copied into OMP configuration. Custom managed MCP files require --force; unmanaged conflicts require manual cleanup.

## Authentication and offline recovery

Set AGENTMEMORY_URL and any explicit AGENTMEMORY_SECRET in OMP's launch environment. Loopback URLs otherwise discover credentials in ~/.agentmemory/.env or ~/.agentmemory/secret; AGENTMEMORY_CREDENTIAL_MODE=explicit disables discovery. Bearer credentials require HTTPS for remote endpoints and redirects are refused.

Capture uses the shared [privacy filters and bounded spool](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md). Temporary failures retry on startup, before prompts, every ten seconds, and on /agentmemory-status. Explicit saves and searches report failure and are not queued. Authentication errors are reported instead of retried forever. Check status for dropped or rejected captures; shutdown finalization is best effort within OMP's two-second budget.

Verify recovery by stopping the server, completing a harmless file operation, and checking the queue. Restart the same server and run /agentmemory-status; pending captures should drain.
