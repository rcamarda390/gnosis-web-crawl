---
title: "Changelog: Fixed (cont. 14)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 14)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-74.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-76.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 14).

## Fixed (cont. 14)

- optimize no longer treats subagent transcripts as your sessions. Claude Code writes each subagent's transcript to its own subagents/agent-*.jsonl file with isSidechain: true on every entry, and optimize counted each one as a user-started session. That inflated the session count in the header and fed the session-level detectors a population that fails their tests by construction: a sidechain is handed a large context and returns a short answer (context-heavy), and it never commits or opens a PR because its parent does (low-worth). Excluded from sidechains now: the header session count, the low-worth-sessions, context-bloat, cost-outliers and capability-reliability detectors, the coaching notes, the file-churn table, the median time-to-first-edit, the worst one-shot category, and the model-default recommendation - plus duplicate-reads, because a subagent starts on a fresh context and re-reading what its parent read is a necessary read, not a repeat. Everything else keeps the full population: build-folder-reads and read-edit-ratio still count calls made inside a sidechain, since reading node_modules or editing without reading is the same waste whoever does it and the CLAUDE.md rule they suggest binds subagents too, and so do the MCP, cache-bloat, ghost-command and configuration-overhead findings. Classification is sticky across the whole file, so calls that appear before the first marked entry are reclassified too, and isSidechain now survives the compact parser's 32 KB large-line path and warm-cache range rebuilds. Nothing is deleted from spend: sidechain tokens, calls and cost stay in every total and in status, and the optimize result cache keys on sidechain identity so a run cannot be served a pre-fix result. Absent markers still read as user-started, so no cache re-parse is needed. (#974)

## Fixed (cont. 15)

- optimize no longer offers claude mcp remove for claude.ai connectors, and its MCP schema-cost estimate is per session. A claude_ai_* namespace that no readable local MCP config claims is a claude.ai connector, managed through /mcp or claude.ai Settings rather than as a local MCP server (a local server that carries the prefix keeps its removal command and gains a same-name connector note); low-coverage findings now render them as a manual follow-up and build --apply plans only for exact local server names found in readable MCP config, so mixed findings remove only the local subset and the "apply-able" subtotal counts only that subset. The same change replaces the old global schema-cost cap with per-session, per-server proportional attribution - a more accurate model that lowers mcp-low-coverage estimates for everyone, connectors or not (on a large corpus roughly by half). (#975, #991)
- Bash command splitting was quadratic on long whitespace-heavy commands. The separator regex retried its leading \s* from every offset; matching the separator alone and widening over whitespace by hand makes cold parse ~24% and warm ~40% faster on large corpora, output unchanged.
- Cold parse no longer retains full message bodies through cached previews. flatSlice skipped its Buffer round-trip for strings already within the bound, but provider adapters pre-truncate user-message previews with .slice(0, 500) before the cache-site call - those pre-sliced views are still V8 SlicedStrings pinning their large parent, so the retention that OOM'd cold parses of large histories survived. The round-trip now always runs.
- Kiro sessions carry the real projectPath (CLI meta.cwd, v2 workspacePaths[0], workspace sessions' workspaceDirectory), so git-repo attribution can resolve them; previously they were attribution-blind. Bumps the kiro parse version, so the first run after upgrade re-parses kiro history once, and kiro sessions in linked git worktrees now group under the main repo.
