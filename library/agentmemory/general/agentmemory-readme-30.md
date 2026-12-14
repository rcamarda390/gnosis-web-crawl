---
title: "agentmemory README: Environment Variables (cont. 1)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Environment Variables (cont. 1)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-29.md
  - by-subject/agentmemory/general/agentmemory-readme-31.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Environment Variables (cont. 1).

## Environment Variables (cont. 1)

Authentication is on by default. Set AGENTMEMORY_SECRET in the server environment or ~/.agentmemory/.env. If unset, the CLI generates a secret, stores it at ~/.agentmemory/secret and mirrors it to secret in the data directory with mode 0600. The CLI and hooks can read local credentials for loopback connections (localhost, 127.0.0.0/8, ::1). For a remote personal daemon, use HTTPS and supply its secret through the client's environment or secure settings. See the [deployment guide](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/README.md) for container credentials.

For a local health check, set AGENTMEMORY_SECRET in this terminal if you supplied it to the daemon. Otherwise, the example reads the generated credential. Keep shell tracing off.

```bash
if [ -z "${AGENTMEMORY_SECRET:-}" ]; then
  read -r AGENTMEMORY_SECRET < "$HOME/.agentmemory/secret"
fi
curl -fsS -H "Authorization: Bearer ${AGENTMEMORY_SECRET:?missing server secret}" \
  http://localhost:3111/agentmemory/health
```

Request rules for writes. POST, PUT, PATCH and DELETE requests to the REST API and the viewer must send Content-Type: application/json (a charset parameter is fine) whenever they carry a body, and an Origin header, when present, must be a loopback origin for the configured REST or viewer port or be listed in VIEWER_ALLOWED_ORIGINS (comma-separated, e.g. https://memory.example.com). Clients that send no Origin header (CLI, hooks, MCP, curl, server-to-server) are unaffected. The viewer also accepts its own origin.

File paths. Endpoints that read or write files (/compress-file, /replay/import-jsonl, /graph/import-graphify) only accept paths under ~/.agentmemory, the instance data directory, or a directory listed in AGENTMEMORY_IMPORT_ROOT (separate several with :, or ; on Windows). /replay/import-jsonl also accepts its default ~/.claude/projects. /obsidian/export stays inside AGENTMEMORY_EXPORT_ROOT and /migrate inside ~/.agentmemory. Symlinks are resolved before every check.

## Environment Variables (cont. 2)

Secret scrubbing. API keys, bearer tokens, PEM private key blocks and credentials embedded in URLs (scheme://user:password@host) are redacted before text is stored, on every write path: observations, remember, evolve, slots, lessons, actions, sketches, signals, checkpoints, imports, jsonl replay, mesh sync, team shares, compression and summary output, crystals and graph nodes.

<details>
<summary>Key endpoints</summary>
