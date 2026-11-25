---
title: "Agents for gnosis-mcp: doc-keeper (sonnet, single-file writes)"
category: agents
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/README.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Agents for gnosis-mcp: doc-keeper (sonnet, single-file writes)."
relates_to:
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-readme.md
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-readme-3.md
---

# Agents for gnosis-mcp

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/README.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Agents for gnosis-mcp: doc-keeper (sonnet, single-file writes).

## doc-keeper (sonnet, single-file writes)

The surgeon — precise, changes to docs that are already in the corpus.
Adds one doc, deletes one doc, patches metadata without re-chunking, or
repairs a doc someone flagged as stale. Owns upsert_doc, delete_doc,
update_metadata and the access-log cleanup; it does not run bulk
ingest, prune, crawl or git-history indexing (that's corpus-sync), and it
does not decide whether drift exists (that's doc-reviewer).

```
"Add the new deployment-safety guide to the index"
→ Read the file
→ extract frontmatter / title / category
→ upsert_doc(...)
→ get_doc(...) to verify
→ report chunks written

"Fix the three drift items in doc-reviewer's report"
→ Read each doc
→ re-verify each claim against source
→ Edit, upsert_doc, stamp last_verified
→ report claims checked / corrected / unverified
```

Requires GNOSIS_MCP_WRITABLE=true on the server. Without it the three
write tools aren't even listed in tools/list.

## corpus-sync (sonnet, bulk ingestion)

The lifecycle operator. Owns gnosis-mcp ingest, ingest-git,
crawl, prune, embed. Handles the flag matrix (--prune,
--wipe, --include-crawled, --since, --sitemap, etc.) so you
don't have to memorize it.

```
"I reorganized the docs folder — the old paths are dead"
→ gnosis-mcp ingest ./docs --embed --prune
→ confirms old paths gone, new paths present
→ before/after stats

"Index stripe.com into my local knowledge base"
→ asks for user OK (always)
→ gnosis-mcp crawl https://docs.stripe.com --sitemap --embed --include "/docs/api/**"
→ reports pages indexed
```

Always runs gnosis-mcp stats before and after so you see the deltas.
Never runs --wipe without explicit user consent.

## doc-reviewer (sonnet, read-only)

Pre-release gate. For each doc in scope: reads the doc, greps the
source code for every function / config / endpoint mentioned, checks
whether they still exist and match the claims. Produces a line-item
drift report.

```
"Audit the docs/integrations/shopify/ folder for drift"
→ list docs in that folder via gnosis search + filesystem
→ for each: extract code references
→ grep source code for each reference
→ drift findings: "docs claim X; code does Y; evidence at path:line"
```

Never modifies docs. Report is input for the human or for
doc-keeper to act on.

## retrieval-eval (sonnet, measurement)

Runs the retrieval harness, diffs against the saved baseline, and — when
something dropped — isolates *which* knob moved it by changing one variable
at a time: chunk size, embedder model/dim, or reranker. Knows the key
limitation and says it out loud: gnosis-mcp eval scores a fixed
in-repo fixture, not your corpus, so corpus-specific numbers come from
tests/bench/bench_real_corpus.py with your own golden query file.

```
"Search feels worse since we re-ingested"
→ gnosis-mcp eval --json  → compare to ~/.local/share/gnosis-mcp/eval-baseline.json
→ corpus harness at the old vs new GNOSIS_MCP_CHUNK_SIZE
→ verdict: chunk size, with the two runs as evidence
```

Sweeps are /gnosis:tune's job; this agent runs targeted comparisons and
reports metrics with their case counts.

## deployment-check (sonnet, read-only verification)

Checks a running shared instance against what its config claims:
GET /health, POST /v1/embed (shape, dim, one vector per input, plus the
401/400/503 negative cases), bearer auth on /api/*, Docker/systemd
plumbing, and whether the SessionStart hook in hooks/hooks.json still
agrees with reality (exit code of gnosis-mcp check in the *client's*
environment).

```
"Is the embeddings service healthy after the upgrade?"
→ curl /health, curl /v1/embed with a 1-text probe
→ unauthenticated + authenticated /api/search (expect 401 / 200)
→ docker inspect health status; gnosis-mcp check exit code
→ pass/fail/skipped table with the raw evidence
```

Never edits config or restarts anything — the fix is reported, not applied.
