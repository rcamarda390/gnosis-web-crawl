---
title: "Security: Request rules for writes"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/security.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Security: Request rules for writes."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-security-3.md
---

# Security

> Source: https://www.agent-memory.dev/docs/security.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Security: Request rules for writes.

## Request rules for writes

| Rule | Applies to |
| - | - |
| Content-Type: application/json required (a charset parameter is fine) | Any POST, PUT, PATCH or DELETE that carries a body |
| A present Origin header must be a loopback origin for the configured REST or viewer port, the viewer's own origin, or listed in VIEWER_ALLOWED_ORIGINS (comma-separated) | Browser-originated writes |
| No origin check; authentication and JSON content-type rules still apply | Requests that send no Origin header: the CLI, hooks, MCP, curl, server-to-server calls |

## Data boundaries

The default daemon stores data on your machine and sends nothing to an outside AI provider. Session content reaches a remote LLM only after you set AGENTMEMORY_LLM_PROVIDER (or opt into the agent-sdk fallback with AGENTMEMORY_ALLOW_AGENT_SDK=true), and reaches a remote embedding provider only after you set EMBEDDING_PROVIDER to a cloud provider. A provider key on its own never turns either on. The chosen provider receives the content needed for its calls; sharing, mesh sync, and exports also move data to their configured destinations. Choose those features according to where the data may be processed. The [privacy policy](by-subject/agentmemory-site/general/agentmemory-site-privacy.md) describes what is stored, where, and for how long.

With AGENTMEMORY_SECRET set and an http:// URL that is not loopback (localhost, 127.0.0.0/8, ::1), the CLI (status, doctor, and other commands), the MCP REST proxy and @agentmemory/mcp, agentmemory-fs-watcher, the OpenCode capture plugin, the Claude Code plugin bridge, and hooks refuse instead of sending the bearer token in clear text. status and doctor exit 1 before sending any request; MCP tool calls fail with the error instead of falling back to the local in-memory store; agentmemory-fs-watcher exits; the OpenCode plugin logs once and sends nothing; hooks print one notice and drop the capture without queueing it. http://localhost.:3111 (trailing dot) does not count as loopback. Use https:// or a loopback tunnel (such as SSH to http://localhost:3111). Without a secret, plain-HTTP LAN and Docker URLs such as http://agentmemory:3111 work as before. OpenClaw, Hermes, and Oh My Pi still only warn unless AGENTMEMORY_REQUIRE_HTTPS=1.

Project and agent filters control retrieval scope. Clients sharing an instance credential do not have separate permissions: use separate instances and credentials when access must be isolated.

## Confined file paths

Endpoints that read or write files resolve symlinks first, then only accept a path inside one of these roots:

| Endpoint | Allowed roots |
| - | - |
| /compress-file | Data dir, ~/.agentmemory, or a directory listed in AGENTMEMORY_IMPORT_ROOT |
| /replay/import-jsonl | Same, plus its default ~/.claude/projects |
| /graph/import-graphify | Data dir, ~/.agentmemory, or AGENTMEMORY_IMPORT_ROOT |
| Obsidian export | AGENTMEMORY_EXPORT_ROOT |
| /migrate | ~/.agentmemory only |

List several roots in AGENTMEMORY_IMPORT_ROOT separated by : (; on Windows).

> [!NOTE]
>
> Confined files are replaced only after the new content is fully written, and a destination that is itself a symlink is refused outright.

## Secret scrubbing

Every write path runs the scrubber on its input before text reaches storage: observations, remember, evolve, slots, lessons, actions, sketches, signals, checkpoints, imports, jsonl replay, mesh sync, team shares, compression and summary output, crystals, and graph nodes. Patterns cover API keys, bearer tokens, PEM private key blocks, and credentials embedded in URLs (scheme://user:password@host). Stored text is also escaped before it goes into the context block injected into an agent's prompt.

Pattern matching does not anonymize all personal or confidential information. Keep sensitive content out of captured prompts and tool output when it must not enter the memory store.

## Status page

GET /agentmemory/status requires the same bearer auth as the rest of the API. It serves HTML for a browser and JSON otherwise, and the HTML ships with no scripts under a strict CSP. See [durability](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md) for what the fields mean.
