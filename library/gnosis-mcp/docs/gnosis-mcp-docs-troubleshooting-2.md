---
title: "Troubleshooting: MCP client integration"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Troubleshooting: MCP client integration."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-troubleshooting.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-troubleshooting-3.md
---

# Troubleshooting

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/troubleshooting.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Troubleshooting: MCP client integration.

## MCP client integration

### Agent says "I can't find any docs on X"
Check in order:

1. gnosis-mcp stats — is the DB actually populated? If zero docs, you
   haven't ingested.
2. gnosis-mcp search "X" from the shell — does it work outside MCP? If
   yes, the MCP transport is the issue.
3. gnosis-mcp check — any errors?
4. Editor config — did you actually wire the server? See
   [llms-install.md](by-subject/gnosis-mcp/general/gnosis-mcp-llms-install.md).

### Stdio client hangs / "server not responding"
- Another gnosis-mcp serve process is holding the SQLite DB open in
  exclusive mode. ps aux | grep gnosis-mcp and kill stragglers.
- Your client is writing non-JSON to stdio. Check the client log — look
  for pre-handshake noise (warnings, print statements).

### "403 / auth" over HTTP
You set GNOSIS_MCP_API_KEY but the client isn't sending the
Authorization: Bearer <key> header, or the header value doesn't match
the env var. curl -H "Authorization: Bearer $KEY" from the shell to
confirm the key itself works.

## Ingestion

### Some files were skipped silently
Content hashing: if the file is unchanged since last ingest, it's skipped.
Use --force to re-ingest anyway, or diff to preview what would happen.

### "Chunk split inside a code fence" — wait, we promised that can't happen
It shouldn't. File an issue with a repro. In the meantime, move the
oversized code block to a sibling file and link to it.

### .ipynb ingested but the cells look weird
We join cell sources in document order, stripping outputs. Executed cells
with escape codes can produce noisy strings. Clear outputs first
(jupyter nbconvert --clear-output ...) or export the notebook to
markdown.

### .pdf ingest dies on a particular file
pypdf (our extractor) fails on malformed / scanned PDFs. Extract
manually with pdftotext and ingest the .txt result.

### Watch mode doesn't notice changes
We use mtime polling (works on every OS, no fsnotify dependency). Some
editors save-atomic (temp-file + rename), which changes the inode; mtime
still updates. If you're on a networked filesystem with mtime quirks,
touch the file manually to force detection.

### "No documents indexed. Run: gnosis-mcp ingest <path>"
Your search query returned zero results AND the chunks table is empty.
Exactly what the message says. Ingest something.

## Search

### Hybrid search isn't faster — in fact it's slower than keyword alone
Reranking is off by default but if you enabled it, expect +20 ms per
query. To confirm:

```bash
time gnosis-mcp search "your query"
GNOSIS_MCP_RERANK_ENABLED=false time gnosis-mcp search "your query"
```

### Semantic results don't look semantic
Check:

1. gnosis-mcp stats — are embeddings actually populated? It reports
   "N chunks with NULL embeddings".
2. You ingested with --embed, or you ran gnosis-mcp embed afterwards.
3. GNOSIS_MCP_EMBED_PROVIDER is set. Without it, queries don't get
   embedded and hybrid degrades to keyword.

### Tuning RRF
GNOSIS_MCP_RRF_K (default 60). Higher values flatten the rank curve and
let vector scores contribute more. If your queries are all keyword-ish
(code, identifiers), lower k (~30). If they're all natural language,
raise it (~120).

## Writes

### upsert_doc returns "write tools disabled"
GNOSIS_MCP_WRITABLE is unset or false. Set it to true in the env
of the server process (not the client).

### upsert_doc returns "content exceeds max_doc_bytes"
50 MB cap. Either split the doc or bump GNOSIS_MCP_MAX_DOC_BYTES. The
default exists so a client bug can't flood your DB with a 2 GB blob.

### Webhook never fires after writes
- GNOSIS_MCP_WEBHOOK_URL unset.
- The target resolves to a private / loopback / link-local IP. By default
  we refuse those (SSRF guard). Logs will say so. Set
  GNOSIS_MCP_WEBHOOK_ALLOW_PRIVATE=true for intentional loopback setups.
- Target returned non-2xx — we don't retry. Check your webhook server log.
