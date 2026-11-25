---
title: "Troubleshooting: Web crawl"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Troubleshooting: Web crawl."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-troubleshooting.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-troubleshooting-2.md
---

# Troubleshooting

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/troubleshooting.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Troubleshooting: Web crawl.

## Web crawl

### "robots.txt disallows this URL"
Respect it. If you own the target and it's a config mistake, fix the
robots.txt. gnosis-mcp will not bypass.

### Crawl finishes with fewer pages than expected
- You passed --max-urls N (default 5000) and hit it.
- Many links point to non-HTML assets (PDFs without [pdf] extra, images).
- --include / --exclude globs filtered them out.
- Rate limiting by the target — retry with exponential backoff
  (currently manual).

### Re-crawl re-fetches everything
The ETag / Last-Modified / content-hash cache lives at
~/.local/share/gnosis-mcp/crawl-cache.json. If you deleted it, or
passed --force, you pay full cost.

## Performance

### Ingestion is slow
Profile:

1. gnosis-mcp ingest --dry-run first — shows the file list without
   writing.
2. Check if --embed is on. Embedding dominates ingest time if so.
3. Split into stages: ingest first, embed separately, so you can
   restart just the embedding pass if it fails.

### Search latency climbs over time
Vacuum the DB:

```sql
-- sqlite
VACUUM;
-- postgres
VACUUM ANALYZE documentation_chunks;
```

Or run gnosis-mcp cleanup --days 30 to shrink the access-log table,
which can grow unbounded.

### Memory climbs in watch mode
Python's weakref isn't always enough with long-lived servers. Known
workaround: restart once a week via systemd RuntimeMaxSec= or Docker
--restart unless-stopped + healthcheck.

## Still stuck?

1. gnosis-mcp check — first 5 lines of output usually localise the
   problem.
2. gnosis-mcp serve --transport stdio 2>/tmp/gnosis.log — full log
   stream.
3. GNOSIS_MCP_LOG_LEVEL=DEBUG gnosis-mcp … — more detail.
4. Open an issue at
   [github.com/nicholasglazer/gnosis-mcp/issues](https://github.com/nicholasglazer/gnosis-mcp/issues)
   with the command you ran, the exact error, and the output of
   gnosis-mcp check.
