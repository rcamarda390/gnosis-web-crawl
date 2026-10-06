# Gnosis vault authoring rules

Audience: Claude in project Gnosis / Web Markdowns. Producer side. Not Cline.
Purpose: know what gnosis expects, so crawl → markdown output retrieves well.
Verified against: gnosis-mcp 0.17.5 (PyPI, 2026-09-11)
Last reviewed: 2026-10-06

Evidence tags used below:

```
Confirmed-PyPI    = stated on pypi.org/project/gnosis-mcp 0.17.5
Confirmed-agent   = stated in upstream doc-keeper agent (sharedcontext.ai)
Confirmed-project = learned in earlier project sessions
Confirmed-old     = stated on older PyPI versions only, may have changed
Inference         = Claude reasoning, test before trusting
```

## What gnosis is

Local search server over a folder of docs. SQLite default. Hybrid search: BM25 keyword plus optional local embeddings. Agent calls search, gets short excerpts (200-800 tokens), not whole files.

Consequence: every chunk must make sense alone. Chunk is what the agent reads.

## Ingest pipeline (what happens to our files)

Confirmed-agent: no frontmatter → title from first H1, category from first path segment.
Confirmed-project: file split at H2. One H2 section = one chunk.
Confirmed-project: files under 50 chars skipped.
Confirmed-PyPI: long section falls back to H3/H4 split. Single code block or table is never split.
Confirmed-source (gnosis-mcp 0.17.5 ingest.py): ingest hashes the whole file text, frontmatter included, and skips files whose hash matches the DB. Ingest adds and updates only. It never deletes unless --prune or --wipe is given. --force ignores the hash.
Confirmed-PyPI: accepted file types:

```
.md .txt .ipynb .toml .csv .json  (core)
.rst .pdf                         (optional extras)
```

Confirmed-project: ingest drops source_url, verified_against, task, last_reviewed from frontmatter. Body blockquote keeps them.

Confirmed-agent: frontmatter fields gnosis understands:

```
title, category, audience, tags, relates_to, relations
```

Confirmed-agent: update_metadata patches title, category, tags without re-chunking.

## Chunk size

Confirmed-agent and project addendum: current default is 2000 chars.
Confirmed-old: 0.6-0.8 docs said 4000. Default changed between versions.
Env var:

```
GNOSIS_MCP_CHUNK_SIZE
```

Confirmed-agent: tune with bench harness against a golden query file, then set env var and re-ingest with wipe:

```
tests/bench/bench_real_corpus.py
```

```
gnosis-mcp ingest ./vault/ --wipe
```

## Rules for every output file

File:

```
2-4 KB soft target. 6.5 KB warns (project guard, not a gnosis limit: gnosis chunks by H2, its only size limit is max_doc_bytes 50 MB on upsert). 8192 chars errors (runaway split), except a file holding a code block or table over 2000 chars that cannot be split: that only warns, because the content is the source's and no split can fix it.
One topic per file.
Never under 50 chars.
Stable file path. Path is the doc identity (get_doc, upsert, prune all key on it).
No timestamps or batch ids in vault file names. Zip names only.
Lowercase, hyphen slugs, task-intent names.
```

Why stable path: rename = old chunks stay in DB until prune runs. Inference: duplicates in search results meanwhile.

Headings:

```
One H1 per file. Descriptive. Product name in it.
Each H2 = one self-contained chunk. Target 2000 chars or less.
H2 title carries the keyword someone would search.
Repeat subject name inside the H2 body when meaning depends on it.
No heading inside a code fence.
No skipped levels. No duplicate H2 titles inside one file.
```

Why: BM25 matches tokens. A chunk saying "Set this to true" with no subject is unfindable. Inference.

Code blocks and tables:

```
Verbatim. Never reflow. Never split.
Each block under chunk size. Over limit = one oversized, badly ranked chunk.
Block over limit and cannot split: put it alone under its own H2, label it, note size in log.
Keep the command or key name in prose next to the block, not only inside it.
```

Frontmatter (top of file):

```yaml
---
title: 
category: 
audience: agent
tags: []
source_url: 
last_reviewed: 
verified_against: 
task: 
relates_to: []
---
```

Body blockquote (right after H1) mirrors the dropped fields:

```
> Source: <url> · Verified against: <version> · Last reviewed: <date> · Task: <sentence>
```

Category:

```
Parent folder name under by-subject/. Keep folder names clean. They become gnosis categories.
```

Links:

```
relates_to in frontmatter = link graph used by get_related.
Plain markdown links and [[wikilinks]] in body also auto-link.
Typed edges optional via relations block.
```

Typed edge names:

```
prerequisite, depends_on, summarizes, summarized_by, extends, extended_by, replaces, replaced_by, audited_by, audits, implements, implemented_by, tests, tested_by, example_of, references
```

Use prerequisite for setup-before-use. Use example_of for example files. Use replaces for version successors. Inference: only where true. No decorative edges.

## Crawl cleaning rules (retrieval-driven)

```
Strip nav, footer, breadcrumbs, cookie text, survey links, "Was this helpful", edit links, permalink anchors.
Strip in-page table of contents. It duplicates headings and pollutes ranking. Inference.
Strip repeated boilerplate that appears on every page. Repeated text dilutes keyword ranking. Inference.
Strip history / changelog blocks unless the user asked for them.
Keep warnings, limitations, defaults, version notes, error strings verbatim.
Images: drop file, keep alt text if it carries meaning. No base64.
Unescape markdown punctuation Firecrawl over-escapes.
```

Links in scraped pages:

```
Target page is in vault → rewrite to a markdown link with the vault-root-relative path (done at build by rewrite_links in sync.py; links land on the page's first chunk).
Target not in vault → keep absolute source URL as plain text. Do not create a wikilink to a file that does not exist.
```

Marker for gaps:

```
Needs verification
```

Never fill a gap from memory.

## Versioning and duplicates

Confirmed-project: one DB serves many subjects.
Rule: two versions of the same docs must not share a path. Put version in subject path or category, and in tags.
Inference: same text under two paths returns twice in search and the agent cannot tell which to trust.
Cline relabel case: same scrape stamped 4.1.16 and 4.0.12 is not two real versions. Do not ingest both into one DB.

## Index files

Objective requires index.md files. They are ingested like any other file.
Inference: index chunks hold many keywords and can outrank real content on broad queries.
Rules:

```
One line per target file: title, path, one-phrase intent.
No pasted content from targets.
Keep each index file under 4 KB. Split by category.
```

## Validation gates (add to validate.py)

Existing:

```
min 50 chars, frontmatter present and complete, fence balance, wikilink resolution (fence-aware), max file size
```

Add:

```
H2 section over chunk size → warn (list file and heading)
Code block or table over chunk size → warn, require labelled standalone H2
Body blockquote present and matches frontmatter values
H1 present, exactly one
Duplicate H2 titles in one file → warn
Duplicate file paths across batches → error
Link to non-existent vault file → error
```

Current mismatch found in project scripts:

```
build.py TARGET_MAX = 4200 (file packing, and H2 split trigger at 5000)
validate.py code block cap = 4200
gnosis default chunk size = 2000
```

Result: H2 sections between 2000 and 5000 chars reach gnosis unsplit by us. Gnosis then splits by H3/H4 on its own. Code blocks 2000-4200 become oversized chunks.
Two fixes, pick one:

```
Option 1: tighten build.py and validate.py to 2000 per H2 and per block. Keep gnosis default.
Option 2: raise GNOSIS_MCP_CHUNK_SIZE to 4200 at ingest. Keep scripts. Risk: bigger chunks, less precise ranking.
```

Recommendation: Option 1, then measure with the bench harness before touching chunk size. Needs a golden query file (below).

## Post-build test (before delivering a zip)

Step 1. Ingest into a throwaway DB:

```
GNOSIS_MCP_DATABASE_URL=/tmp/vault-test.db gnosis-mcp ingest ./vault/ --dry-run
```

Step 2. Real ingest into that DB, then counts:

```
gnosis-mcp stats
```

Step 3. Run 3-5 golden queries per batch. Each query = phrase a user would type, plus expected file path. Pass = expected file in top 5.

```
gnosis-mcp search "<query>" -n 5
```

Step 4. Golden file format upstream expects is in tests/bench/golden-knowledge.jsonl. Copy its shape. Needs verification.
Do not use the eval command as quality proof. Confirmed-PyPI: it ingests nine bundled docs and ten bundled queries. Same numbers for every corpus.

```
gnosis-mcp eval
```

## Alternative pipeline: gnosis built-in crawler

Confirmed-PyPI: gnosis can crawl sites itself via extra web. Confirmed-agent: sitemap or BFS, include/exclude globs, ETag-aware recrawl.

```
pip install gnosis-mcp[web]
```

```
gnosis-mcp crawl https://docs.example.com --sitemap --dry-run
```

Why we do not default to it: output is raw page text, not our micro-files. No frontmatter, no splitting rules, no version stamp, no cleaning control. Also needs internet at crawl time, so it runs on a connected machine only. Crawled docs are treated apart from files at prune time (need include-crawled flag).
Use case: quick bulk crawl for a subject we have not hand-built. Inference. Test before relying.

## Re-ingest rules

```
Reorganized or renamed files → ingest with --prune (Confirmed-agent: single safe command)
Preview first → gnosis-mcp prune ./vault/ --dry-run
Full reset → --wipe. Irreversible. Ask Rob first.
Changed embedder model → old vectors incompatible → --wipe re-ingest required.
```

Flag edit-only-frontmatter case: content hash may skip the file. Needs verification. Fallback: force flag or update_metadata.

## Limits to remember

```
MAX_DOC_BYTES exists (Confirmed-agent: oversized upsert fails silently). Value unknown. Needs verification.
Writes need GNOSIS_MCP_WRITABLE=true. Our vault path does not use writes.
Python 3.11 or newer.
Reranker extra stays off. Confirmed-PyPI: hurt dev-doc retrieval.
Local embedding model downloads on first use. Air-gapped host cannot. Stage by hand. Needs verification.
```

## Needs verification (open)

Answered from gnosis-mcp 0.17.5 source (ingest.py, sqlite_backend.py), 2026-10-06:

```
1. Auto-link inside fenced code: YES. The wikilink regex runs on the raw body, so $[[ inputs.x ]] and bash [[ ]] in code create edges to nonexistent targets (about 70 of 4600 content links in this vault, harmless).
2. Link targets are stored as the raw string and joined to file_path by exact match. Stems and ../relative paths never match. Use vault-root-relative paths (by-subject/<subject>/<category>/<file>.md).
3. relates_to: comma-separated inline value or a YAML list of vault-root-relative paths. A JSON array is split on commas and stored as junk (found and fixed 2026-10-06). Aliased wikilinks [[a|b]] are not extracted.
4. Tiny adjacent H2 merging: still unverified.
5. Title indexed for keyword search: still unverified.
6. Frontmatter fields persisted beyond title, category, tags: still unverified.
7. MAX_DOC_BYTES: 50,000,000, applies to upsert_doc only.
8. Offline embedding model path: still unverified.
9. Chunk size default is 2000 (config.py), minimum 500.
```

Closing the unverified items needs: crawl upstream docs/ingest and docs/config.md into the vault, or a 5-file test ingest and inspection of the DB with get_doc and get_graph_stats.

## Source pages not yet crawled

```
https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/overview.md
https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/cli.md
https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/config.md
https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/tools.md
https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/troubleshooting.md
https://github.com/nicholasglazer/gnosis-mcp/blob/main/llms-full.txt
```

GitHub blob URLs were not fetchable this session (URL gate). Use Firecrawl.
