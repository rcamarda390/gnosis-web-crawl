---
title: "Changelog: Fixed"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Fixed."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-4.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-6.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Fixed.

## Fixed

- Capture: different prompts that Claude Code or Devin send under one prompt_id, such as a message typed while the agent is working, are each stored instead of the second one being dropped as a duplicate (#1876, fixes #1874 reported by @ANGU0521). The session-end back-fill gives each prompt the event id of its own live capture, keeps literal <user_query> markup in Claude Code prompts, and recognizes prompts stored by earlier releases under the old id, so resuming a session after the upgrade does not store them twice (#1885). The session-end hook streams the transcript and stops reading once it has 50 prompts instead of loading the whole file; on a 67 MB transcript peak memory went from 319 MB to 63 MB (#1878, fixes #1856 reported by @fernandezbaptiste, replaces #1858 by @DimitriChrysafis).
- CLI: inline # comments in .env values, as in the commented examples of .env.example, are stripped before the worker sees them; quoted # is kept (#1863 by @DimitriChrysafis, fixes #1861 reported by @Hybrid-Force). The generated Compose project refuses a relative data dir, and on Windows --data-dir and AGENTMEMORY_DATA_DIR get a drive and an APPDATA without a drive or UNC prefix is ignored (#1880). agentmemory connect reads agent config files that contain comments or trailing commas, such as Zed's default settings.json, and keeps the existing settings instead of replacing them; a file it cannot parse is left unchanged and named. Comments are not written back, and the backup connect makes keeps the original (#1849, from #953 by @IgorArkhipov and #966 by @Sushanth012, fixes #952). A stale iii.pid no longer keeps stop from reaching an orphaned worker, and when no engine is found stop no longer suggests killing every port holder (#1879).
- Security: one rule decides where AGENTMEMORY_SECRET may be sent, shared by every client, and the local secret files are read only for loopback URLs (#1883).

## Fixed (cont. 1)

- Graph and search: the retrieval index stores short posting lists inside their root and derives posting digests from the record, so short lists cost one read instead of one per member (#1855, #1884). The mem::remember duplicate check searches only memories, so observations no longer crowd real candidates out of its top 50, and a save on a store with 84,640 indexed documents went from 2,654 ms to 474 ms at p50 (#1872 by @gaodes). GET /agentmemory/graph/query and /agentmemory/graph/stats answer 500 with the real error for a timeout or state error; only a missing graph function still answers 503 "Knowledge graph not enabled" (#1849, from #341 by @wyh0626).
- Reflect and lessons:mem::reflect no longer blocks the worker for 30 to 100 s in its Jaccard clustering fallback. Clusters are built from an integer term index and the work yields to the event loop every 20 ms; the output is the same as before, and 60,000 facts cluster in under a second instead of about 89 s (#1881, fixes #1865 reported by @aberenyi). Replay import keeps a lesson only as a whole sentence, ignores trigger words inside identifiers, wiki links and code, and rejects broken shapes such as unbalanced `**` or brackets (#1886). Facet cleanup on lesson retire and delete runs under the lesson lock, list-item code fences follow CommonMark containment and tab stops, a paragraph after a nested list returns to its parent item, and escaped brackets no longer reject a lesson (#1889, #1894, #1903). Refs #1292 by @ericwalisko; replaces #1864 by @DimitriChrysafis and #1303 by @ericwalisko.
- Providers: OpenAI models that reject max_tokens are retried once with max_completion_tokens, which is then kept, within the original deadline (#1849, from #1275 by @dKaulig, fixes #1219). An OpenRouter answer without content says whether the token limit cut it off or the model returned only reasoning (#1849, from #810 by @lukeaus, part of #808).
