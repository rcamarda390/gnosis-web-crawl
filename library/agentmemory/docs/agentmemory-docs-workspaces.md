---
title: "Private and team workspaces"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Private and team workspaces."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces-2.md
---

# Private and team workspaces

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Private and team workspaces.

A local agent, a cloud worker and a scheduled bot can use the same HTTP operation through POST /agentmemory/workspace. Each client gets its own random bearer token. The worker derives the author from that token. Omitting team selects the author's private records. An explicit team selects only that team's records. A stable project is required in both modes.

This endpoint uses separate state scopes. Your existing memories, legacy team feed, admin API and MCP tools retain their current semantics. The default server secret cannot grant workspace access on its own. Keep the engine, state files, viewer, admin credentials and administrative routes private. Expose only the workspace endpoints you need through an authenticated TLS proxy when clients run remotely. Use one agentmemory writer process per state store. The per-scope mutex and index cache are local to that worker.

The examples follow the current source. If workspace endpoints or tools are missing from a release, [build from the checkout](by-subject/agentmemory/general/agentmemory-readme.md) and use its matching stdio entry point. See the [agent workflow](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-workspaces/SKILL.md) and [generated workspace tool reference](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-workspaces/REFERENCE.md).

## Provision a client

Keep the normal server secret enabled. Put workspaces.json in the server's data directory, beside its state store. Only the server administrator should be able to change this file. Missing, invalid or ambiguous policies deny access. Each principal ID and token hash must be unique.

Generate a different random token per principal in a secret manager. The shell examples use AM_WORKSPACE_TOKEN for the current principal and AM_URL for the server origin, such as http://127.0.0.1:3111 for local development. The following prints only its SHA-256 digest. Use a random token of at least 32 bytes encoded as hex or base64url.

```sh
node -e 'const token = process.env.AM_WORKSPACE_TOKEN; if (!token || token.length < 32) process.exit(1); console.log(require("node:crypto").createHash("sha256").update(token).digest("hex"))'
```

Replace both placeholders below with distinct lowercase hex digests. Use a temporary file with mode 0600 and rename it into place. The worker reads the policy on each request and rechecks it after acquiring the project's memory or job queue lock. A slow memory lookup leaves the queue free for lease checks and renewals. To revoke a principal, remove it. To rotate a token, keep the ID and replace the digest. Never reassign an ID to a different person. Optional expiresAt is Unix time in milliseconds.

```json
{
  "principals": [
    {
      "id": "developer",
      "tokenSha256": "<developer digest>",
      "grants": [{ "team": "atlas", "permissions": ["read", "write", "forget", "export"] }]
    },
    {
      "id": "cloud-reader",
      "tokenSha256": "<cloud digest>",
      "grants": [{ "team": "atlas", "permissions": ["read"] }]
    }
  ]
}
```
