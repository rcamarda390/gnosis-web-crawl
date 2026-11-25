---
title: "Status: Step 5 — server transport (HTTP deployments only)"
category: skills
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/status/SKILL.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Status: Step 5 — server transport (HTTP deployments only)."
relates_to:
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-status-skill.md
---

# Status

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/status/SKILL.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Status: Step 5 — server transport (HTTP deployments only).

## Step 5 — server transport (HTTP deployments only)

If the server runs as streamable-HTTP (not stdio):

```bash
curl -fsS http://127.0.0.1:8000/health | jq .
```

Expected:

```json
{
  "status": "ok",
  "version": "0.11.0",
  "docs": 412,
  "chunks": 1247,
  "backend": "sqlite"
}
```

Common failures:

- Connection refused → server isn't running
- 401 → GNOSIS_MCP_API_KEY is set but the probe didn't send a Bearer
  token. Note: /health is always public; 401 there suggests an
  unusual reverse-proxy config
- 500 → check server logs (journalctl -u gnosis-mcp -f or
  docker logs gnosis-mcp)

## Step 6 — access log (diag mode)

If users complain about stale "most popular" results from
get_context:

```sql
-- in the SQLite DB:
SELECT count(*) FROM search_access_log WHERE timestamp > datetime('now', '-30 days');
```

- Zero rows and GNOSIS_MCP_ACCESS_LOG=false → logging disabled by
  config (intentional for privacy-sensitive deployments)
- Zero rows and logging enabled → search_docs + get_doc haven't
  been called yet; expected on a fresh install

Purge old rows with gnosis-mcp cleanup --days 30 (weekly cron).

## Quick mode

Just steps 1 and 2. Skip embeddings/reranker/transport checks.

```
Connectivity: ✓
Docs:         412 / Chunks: 1,247
```

## Full report format

Always include these fields when giving the user a status summary:

```
## gnosis-mcp status

Server:       running (stdio | streamable-http) · v0.11.0
Backend:      sqlite / postgres
DB path:      ~/.local/share/gnosis-mcp/docs.db
Schema:       current ✓
Docs:         412
Chunks:       1,247 (avg 3.0/doc)
Embeddings:   1,247 / 1,247 (100 %)
Chunk size:   2000 chars (v0.11 default)
Writable:     false  (set GNOSIS_MCP_WRITABLE=true to enable upserts)
Reranker:     disabled  (recommended on dev docs)
Access log:   enabled, 1,289 entries in last 30 days

Known issues: none   OR   <list each found>
Recommended:  <one-line next action>
```

## See also

- /gnosis:setup — first-time setup wizard
- /gnosis:ingest — populate / re-populate / prune the corpus
- /gnosis:tune — find the chunk size / retrieval config optimum
- [Troubleshooting guide](https://gnosismcp.com/doc/docs/troubleshooting)
  for every known error message
