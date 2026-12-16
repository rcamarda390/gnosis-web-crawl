---
title: "Changelog: Fixed (cont. 2)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Fixed (cont. 2)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-5.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-7.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Fixed (cont. 2).

## Fixed (cont. 2)

- REST:POST /agentmemory/consolidate forwards only project (non-empty string) and minObservations (positive integer), answers 400 for other values, and answers 500 with the message when a run fails (#1849, from #1041 by @ziishanahmad, fixes #1008).
- Hooks: hooks fall back to AGENTMEMORY_URL in ~/.agentmemory/.env, as the secret already did; the HTTPS rule for remote URLs still applies (#1849, from #975 by @SSgumS). PreToolUse reads the file names of a Codex apply_patch call and sends them to enrichment (#1849, from #1016 by @nikitakarimoffaipro-png).
- pi:memory_health, /agentmemory-status and the status bar say what the health probe saw (auth needed, wrong route, server error, timeout, a name that does not resolve or a failed connection) instead of calling every failure "unreachable". A server that answered with an HTTP status is never called unreachable (#1871 by @gaodes, for #1862).
- Windows: the Hermes provider mirrors native memory writes on Windows by locking with msvcrt when fcntl is missing. Hints print ~/.agentmemory/.env instead of the full C:\Users\... path. The Codex plugin packaging script uses the system tar.exe when zip is not installed. .gitattributes checks text files out with LF, so a CRLF checkout no longer rewrites the generated hook scripts (#1851, supersedes #1262, #1263 and #1265 by @anhtahaylove).

## Infrastructure

- CI runs the unit tests on Windows (windows-latest, Node 24) (#1851, for #1264 by @anhtahaylove). The Windows release gate saves a memory, restarts the worker from %SystemRoot%\System32 and checks the memory survived (#1880). The graph index release gate sets AGENTMEMORY_GRAPH_BUDGET_MS=5000 and checks the automatic upgrade from a planted schema 3 index (#1852, #1884). The OpenAI retry budget tests use a controlled clock (#1850). The reflect yield tests bound the event-loop gap by run time, and a session-end test pairs back-fills by event id instead of arrival order (#1888, #1891). Documented counts and README diagrams are synced with the source (#1875, #1888).
- The npm package description now says what agentmemory does instead of naming the engine it runs on.
- Website: agent-memory.dev answers Accept: text/markdown with Markdown, serves an OpenAPI 3.1 description of the local REST API generated from the route registrations (npm run docs:check fails when it is stale), an RFC 9727 API catalog, JSON-LD, /about and /contact pages, and RFC 9457 problem details for 404s; llms.txt describes when and how an agent should use agentmemory and names the official CLI. The footer has assistant logos and a Gemini option, and every page and the docs get their own dark social preview card (#1890, #1892, #1893, #1902, #1904).

## Issues closed

#913, #952, #1008, #1151, #1219, #1854, #1856, #1857, #1861, #1865, #1874. Addressed and still open: #1264 (#1851), #1862 (#1871). Partly addressed and still open: #808 (#1849, #1882), #1292 (#1886, #1889, #1894, #1903).

## [v0.9.34](https://www.agent-memory.dev/changelog\#v0.9.34)

Nov 28, 2026
