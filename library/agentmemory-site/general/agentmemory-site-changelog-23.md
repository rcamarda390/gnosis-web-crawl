---
title: "Changelog: Added (cont. 3)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Added (cont. 3)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-22.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-24.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Added (cont. 3).

## Added (cont. 3)

- pi extension: capture parity with the Claude Code plugin. Session registration on start (after the health check populates reachability, so it fires on the first session of a fresh process), prompt capture on submit (deduped in a 5-minute client window against auto-retry re-submissions; stored with user-channel provenance), per-tool observations from tool_result (server inferType classifies command\_run / file\_edit / file\_read; AGENTMEMORY_TOOL_OBSERVE=0 opts out), turn capture slices raised 500/4000 → 8000/8000, memory_save scoped to the current project instead of the global bucket, session end + one cross-session consolidate run on real quit only (/new, /resume, /fork, reloads excluded; no client-side summarize call — session/end already fans out the summary, avoiding the double-summarize the Stop hook had), status checks accept status: "ok", and the status refresh no longer throws a stale-context error when the session is replaced mid-health-check. Live-verified on pi v0.84.2: prompt + turn observations landed and the session closed as completed on quit. Codex executes only hooks with a recorded trusted_hash and shows its "Hooks need review" approval prompt exclusively in the interactive TUI, so a codex exec-only workflow left the freshly installed hooks silently inert. connect codex --with-hooks now warns to launch codex once and choose "Trust all and continue" (and to re-approve after upgrades, since refreshed paths change the hash). Found by live-testing the documented flow end to end.

## Added (cont. 4)

- connect pi actually installs. The pi adapter was a stub that printed manual copy instructions because integrations/ never shipped in the npm package. The extension source now ships, and connect pi copies it into ~/.pi/agent/extensions/agentmemory/, which pi auto-discovers — no settings.json edit, /reload picks it up live. Idempotent by content compare; --force and stale copies refresh with a backup. integrations/pi is also a proper pi package now (pi-package keyword, pi.extensions manifest, peer deps on @earendil-works/pi-coding-agent \+ typebox; private, local installs only — pi install ./integrations/pi from a checkout), and the extension's type import moved off the renamed upstream package name.
- DeepSeek Harness connector.agentmemory connect dsh appends an @deepseek-ai/dsh-mcp-client row to the home-level $DSH_HOME/cordis.patch.yml, the machine-local patch layer every Harness profile loads. --with-hooks adds full auto-capture: the bundled Claude Code hook scripts run through Harness's first-party @deepseek-ai/dsh-hooks-claude-code bridge (SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop) via a manifest written to $DSH_HOME/agentmemory.hooks.json with absolute script paths. Idempotent, --force replaces the rows, honors DSH_HOME.
- Viewer clarity pass. Two-pane session explorer (list beside a sticky detail panel on wide screens), dashboard stat cards that navigate to their tabs, memory and lesson rows that expand to the full stored record with raw JSON and origin provenance, type-clustered graph layout with label collision avoidance when relations are sparse, health notes translated from machine slugs into sentences, honest zero states for consolidation and graph, and the official icon as the favicon.
- --data-dir flag and AGENTMEMORY_DATA_DIR so iii-engine state lives outside repositories, with gated legacy ./data adoption and Docker-volume preservation (#314)
