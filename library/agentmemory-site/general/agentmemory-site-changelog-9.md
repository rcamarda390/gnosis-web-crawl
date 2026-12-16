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
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-8.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-10.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Fixed (cont. 2).

## Fixed (cont. 2)

- MCP:memory_save accepts concepts and files as arrays and forwards ttlDays and sourceObservationIds (#1745). The stdio transport treats a stdout EPIPE as a client disconnect, not a crash, so normal client shutdowns no longer write mcp-crash.log entries (#1797 by @m1l0rdz). The status resource and consolidation status use key counts instead of loading every record (#1789, #1772 by @zack-dev-cm). The memory_recall description says that it does not return lessons and names memory_lesson_recall and memory_smart_search (#1829).
- Compression: a raw & or < that the model did not escape, as in 2>&1, git status && npm test or Vec<Row>, no longer makes parse_failed permanent. The retry prompt names the escaping rule, the real error is logged, and a timeout is stored as compression_timeout (#1822).
- Reflect: without a concept graph, reflect builds every cluster instead of stopping at the first word that already joined one (#1833). The scheduled consolidation gives reflect a time budget: reflect starts another LLM call only while it still fits, answers before the pipeline stops waiting, and skips clusters whose evidence has not changed, so a run that was cut short continues on the next one (#1832 by @MatejZeman02).
- MCP bridge identity: the stdio bridge sends its AGENT_ID and scope to the server, so bridged saves and actions are no longer stored without an agent and an isolated bridge filters its reads. An explicit agentId in the call wins, then the agent of a server that runs isolated, then the bridge agent. A configured AGENT_ID of * is an agent name, not the wildcard (#1846, based on #1830 by @LuckVd).
- Graph index: new retrieval index builds spread their data over 64 state scopes and rewrite only the scopes that changed, instead of one scope that the file-backed state worker stops saving near 1 GiB (#1840).

## Fixed (cont. 3)

- Consolidation: the semantic tier shows the model the known facts with their ids and reinforces a fact the model marks as a restatement, or one that only adds filler words, instead of storing a reworded copy. A changed number, a swapped word or an added negation stores a new fact (#1793).
- Status: function health follows the last 10 calls, so a fixed provider clears the warning. The status page and the viewer name that window next to the failure rate (#1794).
- The pi extension keeps the previous working directory when a host omits ctx.cwd (#1807). Pi recall injects the narrative of each hit instead of the title only, and saved memories lead the block ahead of raw observations (#1826 by @jmlheureux).
- Audit: the recall query stored in a lesson_recall or insight_search audit row is capped at 500 characters, with the original length kept (#1804 by @b84330808, part of #1792).
- Index and recall:GET /agentmemory/status reports why the vector backfill is paused (#1820). A supersede that stopped between its two writes is repaired at the next keyword rebuild, for the whole version chain, and each repair writes a heal audit row. Memory import rejects a repeated memory id. File history reads the project session index and no longer scans every session (#1725, #1733). memory_lesson_recall is part of the core tool set, which now has 9 tools (#1837). (#1841)
- PreToolUse enrichment passes the project to file-context and loads session history concurrently (#1747).

## Fixed (cont. 4)

- CLI:agentmemory connect works on native Windows (#1754). connect and status say when an agent is connected with MCP only and captures nothing on its own (#1756). status explains an iii engine that runs without the agentmemory worker (#1758). agentmemory demo waits until seeded observations are searchable (#1760). Generated Compose YAML no longer repeats env-file values, including provider keys, as explicit worker overrides (#1769 by @zack-dev-cm). A stale Compose PID from before a reboot no longer blocks startup when the process identity cannot be read (#1805).
