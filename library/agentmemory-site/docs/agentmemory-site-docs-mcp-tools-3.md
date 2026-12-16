---
title: "MCP tools: Team and mesh"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/mcp-tools.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use MCP tools: Team and mesh."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools-2.md
---

# MCP tools

> Source: https://www.agent-memory.dev/docs/mcp-tools.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP tools: Team and mesh.

## Team and mesh

| Tool | Description |
| - | - |
| memory\_team\_share | Share a memory or observation with team members. |
| memory\_team\_feed | Get recent shared items from all team members. |
| memory\_mesh\_sync | Sync memories and actions with peer agentmemory instances for multi-agent collaboration. |

## Governance and health

| Tool | Description |
| - | - |
| memory\_governance\_delete | Delete specific memories with audit trail. |
| memory\_audit | View the audit trail of memory operations. |
| memory\_diagnose | Run health checks across all subsystems (actions, leases, sentinels, sketches, signals, sessions, memories, mesh). Identifies stuck, orphaned, and inconsistent state. |
| memory\_heal | Auto-fix all fixable issues found by diagnostics. Unblocks stuck actions, expires stale leases, cleans up orphaned data. |
memory\_audit returns { entries, legacyFrozen, legacyFrozenBytes } instead of a bare list. memory\_governance\_delete counts only memories it actually deleted: absent ids come back in notFound, failed deletes in failed and failures, and success: false when anything failed. memory\_diagnose and memory\_heal also handle the lessons category (categories: ["lessons"], dryRun: true to preview) to find and reset older replay-imported lesson fragments pinned against decay.

## Sessions and profile

| Tool | Description |
| - | - |
| memory\_sessions | List recent sessions with their status and observation counts. |
| memory\_profile | User/project profile with top concepts and file patterns. |
| memory\_commit\_lookup | Look up the agent session(s) that produced a specific git commit, given its SHA. Returns the commit metadata and linked sessions. |
| memory\_commits | List recent commits linked to agent sessions, optionally filtered by branch or repo. |
