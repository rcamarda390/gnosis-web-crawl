---
title: "Agents for gnosis-mcp: How they compose (common flows)"
category: agents
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/README.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Agents for gnosis-mcp: How they compose (common flows)."
relates_to:
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-readme.md
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-readme-2.md
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-readme-4.md
---

# Agents for gnosis-mcp

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/README.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Agents for gnosis-mcp: How they compose (common flows).

## How they compose (common flows)

### Daily: searching before coding

```
spawn: context-loader
  ↓
  "Working on the billing refactor; load relevant docs"
  ↓ (returns 5 top docs on billing)

spawn: doc-explorer
  ↓
  "Tell me how the Stripe webhook signature verification works"
  ↓ (searches, reads, explains with citations)
```

### After a feature ships

```
spawn: corpus-sync
  ↓
  "Index the new docs I wrote in docs/features/price-rules/"
  ↓ (gnosis-mcp ingest → stats delta)

spawn: doc-reviewer     (optional, before release)
  ↓
  "Audit all price-rules docs against the actual implementation"
  ↓ (drift report)

spawn: doc-keeper
  ↓
  "Fix the three drift items in the report"
  ↓ (reads each doc, edits, upserts)
```

### After every ingest: did retrieval hold?

```
spawn: corpus-sync
  ↓
  "Re-ingest ./docs at the new chunk size"
  ↓ (stats delta)

spawn: retrieval-eval
  ↓
  "Quality held, or which knob moved it?"
  ↓ (metrics + baseline delta + one attribution verdict)
```

### Deploying or upgrading a shared instance

```
spawn: deployment-check
  ↓
  "New container is up — verify /health, /v1/embed, auth, and the startup hook"
  ↓ (pass/fail/skipped table with raw evidence)
```

### Onboarding a new vendor dependency

```
spawn: corpus-sync
  ↓
  "Crawl the LaunchDarkly docs so they're searchable locally"
  ↓ (confirms URL, runs crawl with --sitemap, reports pages)

spawn: doc-keeper
  ↓
  "Tag every LaunchDarkly doc with category=integrations"
  ↓ (iterates update_metadata over the crawled paths)
```

## Customization

### Switch models

Edit model: in the frontmatter. Supported aliases: opus, sonnet,
haiku. For cost-sensitive users, context-loader and doc-explorer
can run on haiku (the former already does).

### Add project-specific tools

Every agent here restricts itself with the real frontmatter fields:
tools: (allowlist) and disallowedTools: (denylist). Add to whichever
fits. Common additions:

- Bash — for project-specific shell (tests, builds, migrations)
- Edit / Write — for agents that modify files (doc-keeper already has
  both; the report-only agents deny them)
- mcp__postgres__query — if your project has a Postgres MCP server for
  schema introspection

Both fields accept MCP server-level patterns: mcp__gnosis (or
mcp__gnosis__*) grants or removes every tool from that server, and
mcp__* in disallowedTools removes every MCP tool. If both fields are
set, disallowedTools is applied first, then tools is resolved against
what remains.

### Scope an agent to gnosis-mcp only

List the gnosis tools you want in tools: and nothing else — that already
scopes the agent to one MCP server, because unlisted tools from other
servers simply aren't in its pool. There is no allowedMcpServers field.
To keep agents from spawning further subagents, omit Agent from tools:.

### Scope-by-directory

There is no per-agent path field: allowedPaths does not exist, and Claude
Code's path-scoped permission rules apply to the whole session, not to one
subagent. In practice you scope an agent by saying so in the delegation
prompt ("only touch docs/**"), and you enforce it with session-level
permissions.allow / permissions.deny rules in settings.json when it
has to be a hard boundary.

## Requirements

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) CLI or
  IDE extension (subagent frontmatter is Claude Code's format; other
  clients would need these files adapted)
- gnosis-mcp server running (stdio, streamable-http, or sse)
- For the MCP write tools (doc-keeper): GNOSIS_MCP_WRITABLE=true, or the
  tools aren't listed at all
- For embeddings: pip install 'gnosis-mcp[embeddings]'
- For web crawl: pip install 'gnosis-mcp[web]'

corpus-sync needs none of the env gates: the CLI (ingest, prune,
crawl, embed) writes straight to the database and does not consult
GNOSIS_MCP_WRITABLE.
