---
title: "Manage: stats — corpus inventory"
category: skills
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/manage/SKILL.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Manage: stats — corpus inventory."
relates_to:
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-manage-skill.md
---

# Manage

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/manage/SKILL.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Manage: stats — corpus inventory.

## stats — corpus inventory

Read-only, doesn't need WRITABLE. Good "am I running the server I
think I am?" check.

```
mcp__gnosis__get_graph_stats()
```

Report:

```
docs         412
chunks     1,247
orphans       18         # nodes with zero edges
hubs:
  README.md              37 links
  docs/tools.md          24 links
  docs/config.md         19 links
edges by type:
  related           612
  content_link      410
  git_co_change     225
```

Useful for spotting a too-flat graph (many orphans) or a single
megahub (star-shaped corpus).

## See also

- /gnosis:ingest — bulk operations (first ingest, re-ingest, prune,
  git history, web crawl)
- /gnosis:search — queries that return docs
- /gnosis:status — server connectivity + schema health
- [MCP tool reference](https://gnosismcp.com/doc/docs/tools) —
  every tool and parameter

## Reminders

- All write tools require GNOSIS_MCP_WRITABLE=true
- Gnosis chunks at H2 boundaries, with a default target of 2000
  characters per chunk in v0.11 (was 4000 in v0.10)
- Content hashing is per-chunk — unchanged files skip re-processing on
  subsequent ingests
- Frontmatter is extracted automatically (title, category,
  audience, tags, relates_to, relations)
- Writes trigger a webhook if GNOSIS_MCP_WEBHOOK_URL is set
  (SSRF-guarded — private IPs refused unless _WEBHOOK_ALLOW_PRIVATE=true)
