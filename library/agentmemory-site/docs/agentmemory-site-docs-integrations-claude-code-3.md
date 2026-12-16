---
title: "Claude Code: Capture model (cont. 1)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/claude-code.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Claude Code: Capture model (cont. 1)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code-2.md
---

# Claude Code

> Source: https://www.agent-memory.dev/docs/integrations/claude-code.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Claude Code: Capture model (cont. 1).

## Capture model (cont. 1)

\*\*Repeated prompts are kept.\*\* Each hook sends a stable event id with every observation. When the payload gives none, the id includes the hook's own timestamp, so submitting the same prompt text twice stores two observations instead of deduping on content; a genuine retry of the same event still reuses its id.
\*\*Auth needs no setup.\*\* The hooks read the generated ~/.agentmemory/secret for loopback requests the same way the CLI and viewer do, so capture keeps working with no change unless you have set your own AGENTMEMORY\_SECRET.

## Troubleshooting

> [accordion] Hooks fallback skipped: could not locate bundled plugin/ directory
>
> The installer walks up from the installed package looking for plugin/scripts/ and plugin/hooks/. This fails when the npx cache is broken or the package was installed without its files payload. Reinstall with npm install -g @agentmemory/agentmemory and re-run the connect command. MCP wiring is unaffected by this skip.
> [accordion] Verification failed after write
>
> The adapter re-reads ~/.claude.json after writing and refuses to report success if mcpServers.agentmemory is missing. This indicates another process rewrote the file concurrently. Close Claude Code, restore from the printed backup path if needed, and re-run connect claude-code --force.
> [accordion] Old sessions missing after fresh install
>
> Claude Code's cleanupPeriodDays (default 30, in ~/.claude/settings.json) deletes JSONL transcripts older than that window. agentmemory import-jsonl can only import what still exists under ~/.claude/projects/. Wire the hooks so each turn is captured live, and raise cleanupPeriodDays if you want a deeper import backlog.
Adapter source: src/cli/connect/claude-code.ts. Hook manifest: plugin/hooks/hooks.json.
