---
title: "Changelog: Changed"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: Changed."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-5.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-7.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Changed.

## Changed

- Re-ingest to pick up preamble content. chunk_by_headings started its
  first chunk at the first H2, so the H1 and the introductory prose never became
  chunks: text in that region was unsearchable, and a document's title came out
  as its first H2. A document whose unique phrase lived in the intro could not be
  found by search_docs at all. Applying this to an existing corpus needs
  gnosis-mcp ingest <path> --force: ingest skips files whose content hash is
  unchanged, and the files have not changed, so a plain re-ingest reports
  everything "unchanged" and re-chunks nothing. Run gnosis-mcp embed afterwards
  to restore vectors for the re-chunked documents, which re-chunking deletes.
- get_related is monotonic in depth. depth=2 returned _fewer_ rows than
  depth=1 (5 → 3 → 3) because the traversal deduplicated results on the target
  path, discarding the first hop's parallel edges — the same neighbour reached in
  the opposite direction, or through a second relation type. Deeper traversal is
  now a superset of shallower.
- The default reranker model is one that exists. config.py defaulted to
  onnx-community/ms-marco-MiniLM-L6-v2-ONNX, which returns HTTP 401, while
  rerank.py's own default was already the correct
  cross-encoder/ms-marco-MiniLM-L6-v2. Both now agree, and an unfetchable model
  fails with the URL, the status and both remedies instead of a silent fallback.
- export -f csv reports the real chunk count. It previously counted blank lines
  in the joined content, reporting 6 chunks for a 2-chunk document.
- crawl honours XDG_DATA_HOME for its cache. The path was hardcoded, so an
  isolated run — a test, a container, CI — wrote into the user's live cache.
- Agent definitions under agents/ no longer claim write access they should not
  have, and no longer document CLI flags that do not exist.

## Fixed

- serve --rest with --transport streamable-http no longer breaks /mcp.
  Every MCP request returned HTTP 500 while the REST routes worked: the combined
  app mounted the MCP app but ran only the REST lifespan, and Starlette never
  enters a mounted sub-app's lifespan — which is where FastMCP starts the
  streamable-HTTP session task group. Both surfaces now serve one port as
  documented.
- diff and ingest agree about PDFs. Ingest hashed raw bytes while diff
  hashed decoded text, so every PDF was reported as modified forever.
- A total embedding failure is no longer exit 0 (contributed by
  @kikeamzar in #11). embed and ingest --embed reported success while
  embedding nothing, which any wrapping script or CI read as a healthy run.
- fix-link-types crashed with an unhandled IntegrityError on the upgraded
  database shape it exists to migrate.
- Documentation corrected where it disagreed with the code: ingest-git and
  crawl flags that do not exist, eval described as evaluating your corpus
  when it uses a fixed fixture, GNOSIS_MCP_PUBLIC_PATHS documented but never
  implemented, and four wrong REST response samples.

## Security

## [0.15.0] - 2026-09-10

This release is the first that treats a non-Claude MCP client as a first-class
caller. Every fix below was found by wiring gnosis-mcp into a second client and
watching what that client actually saw over the wire.
