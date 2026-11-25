---
title: "Setup: Optional — extras"
category: skills
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/setup/SKILL.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Setup: Optional — extras."
relates_to:
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-setup-skill.md
---

# Setup

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/setup/SKILL.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Setup: Optional — extras.

## Optional — extras

### Git history

```bash
gnosis-mcp ingest-git . --since 6m --embed
```

### Web crawl (vendor docs → local index)

```bash
gnosis-mcp crawl https://docs.stripe.com --sitemap --embed
```

### Watch mode (no cron needed)

```bash
gnosis-mcp serve --watch /path/to/docs --transport streamable-http --rest
```

### Writes from your agent

Off by default for safety. Enable only if you want your agent to call
upsert_doc / delete_doc / update_metadata:

```bash
export GNOSIS_MCP_WRITABLE=true
```

### PostgreSQL

```bash
export GNOSIS_MCP_DATABASE_URL="postgresql://user:pass@localhost:5432/mydb"
psql "$GNOSIS_MCP_DATABASE_URL" -c "CREATE EXTENSION IF NOT EXISTS vector;"   # hybrid search
gnosis-mcp init-db && gnosis-mcp ingest /path/to/docs --embed
```

### REST API on the same port

```bash
gnosis-mcp serve --transport streamable-http --rest
```

Then: curl http://127.0.0.1:8000/api/search?q=auth&limit=5.

Add Bearer auth for any non-localhost exposure:

```bash
export GNOSIS_MCP_API_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
```

## Notes

- Re-running ingest is cheap — content hashes skip unchanged files
- Watch mode beats cron — mtime polling + debounce, no fsnotify dep
- Chunk size defaults to 2000 characters (peak of the v0.11 sweep on real
  dev-docs). Tune it against your own queries with /gnosis:tune
- Rerankers are off by default: they help in some domains, hurt in
  others. Run /gnosis:tune full to find out which applies to your
  corpus before enabling
- PostgreSQL is a drop-in swap: set GNOSIS_MCP_DATABASE_URL and
  re-run init-db + ingest. Same tool API.
