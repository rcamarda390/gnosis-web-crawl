---
title: "The security model, in plain language"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/security
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use The security model, in plain language."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-security-2.md
---

# The security model, in plain language

> Source: https://www.agent-memory.dev/security · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use The security model, in plain language.

## [What runs where](https://www.agent-memory.dev/security\#what-runs-where)

A default install starts three listeners on your machine. All three bind to 127.0.0.1.

| Port | Process | Purpose |
| --- | --- | --- |
| 3111 | iii Worker Compose (http worker) | REST API and MCP over HTTP |
| 3113 | agentmemory | Real-time viewer |
| 49134 | iii engine | Internal Worker WebSocket for the Compose-managed state, http, and agentmemory workers |

Configuration and the secret live in ~/.agentmemory. Stored state lives in the platform data directory: ~/Library/Application Support/agentmemory on macOS,$XDG_DATA_HOME/agentmemory or ~/.local/share/agentmemory on Linux, and%APPDATA%\agentmemory on Windows. AGENTMEMORY_DATA_DIR moves it.

## [Authentication is on by default](https://www.agent-memory.dev/security\#authentication-is-on-by-default)

When AGENTMEMORY_SECRET is not set, the server generates a random secret on first start and writes it to ~/.agentmemory/secret with mode 0600. Personal clients read this file for loopback connections. Secrets are compared in constant time.

```
curl -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" \
  http://localhost:3111/agentmemory/health
```

Set AGENTMEMORY_SECRET explicitly for remote access to the personal API. Mesh sync requires it on both peers.

## [Workspace access](https://www.agent-memory.dev/security\#workspace-access)

Give each client its own bearer token for /agentmemory/workspace or/agentmemory/workspace/mcp. The server secret alone cannot open a workspace. For MCP over stdio, set AGENTMEMORY_URL and AGENTMEMORY_WORKSPACE_TOKEN. That process exposes only workspace tools.

For remote agents, expose only the workspace routes they need over HTTPS. The [workspace guide](https://github.com/rohitg00/agentmemory/blob/main/docs/workspaces.md) explains how to grant and revoke team permissions.

## [Requests from browsers](https://www.agent-memory.dev/security\#requests-from-browsers)

Writes to the REST API and the viewer must send Content-Type: application/json. When a request carries an Origin header, it must be a loopback origin for the configured ports or be listed inVIEWER_ALLOWED_ORIGINS. A web page you happen to visit cannot write to your memory.

## [File access is confined](https://www.agent-memory.dev/security\#file-access-is-confined)

Endpoints that read or write files only accept paths under ~/.agentmemory, the data directory, or a directory you list in AGENTMEMORY_IMPORT_ROOT. Symlinks are resolved before every check.

## [What gets captured, and how to limit it](https://www.agent-memory.dev/security\#what-gets-captured-and-how-to-limit-it)

Hooks capture your prompts, the tools your agent calls and a bounded copy of their output. Tools namedmemory_* and a few discovery tools are skipped by default.

- AGENTMEMORY_CAPTURE_DENY adds tool names or globs to skip.
- AGENTMEMORY_CAPTURE_ALLOW captures only the tools you list.
- AGENTMEMORY_CAPTURE_OUTPUT_MAX caps how much tool output is stored per observation.
- Text inside <private> tags is replaced with [REDACTED] before it is stored.

## [Secrets are redacted before storage](https://www.agent-memory.dev/security\#secrets-are-redacted-before-storage)

Captured text is scanned before it is written. API keys, bearer tokens, private key blocks, credentials in URLs, and common token formats from model providers, GitHub, GitLab, Slack, AWS, Google and npm are replaced with[REDACTED_SECRET]. The offline capture spool applies the same redaction and is private to your user. Pattern matching catches common formats, not every secret, so keep secrets out of prompts when you can.

## [Export and deletion](https://www.agent-memory.dev/security\#export-and-deletion)

memory_export and GET /agentmemory/export export personal records.memory_governance_delete deletes personal records and logs the deletion.

Workspace records are separate. Use workspace_export for a project in your private workspace or a specific team. The export includes earlier versions. Use workspace_forget on each version you want to remove.
