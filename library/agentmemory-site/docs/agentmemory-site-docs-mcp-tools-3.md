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
| memory_team_share | Share a memory or observation with team members. |
| memory_team_feed | Get recent shared items from all team members. |
| memory_mesh_sync | Sync memories and actions with peer agentmemory instances for multi-agent collaboration. |

## Governance and health

| Tool | Description |
| - | - |
| memory_governance_delete | Delete specific memories with audit trail. |
| memory_audit | View the audit trail of memory operations. |
| memory_diagnose | Run health checks across all subsystems (actions, leases, sentinels, sketches, signals, sessions, memories, mesh). Identifies stuck, orphaned, and inconsistent state. |
| memory_heal | Auto-fix all fixable issues found by diagnostics. Unblocks stuck actions, expires stale leases, cleans up orphaned data. |

memory_audit returns { entries, legacyFrozen, legacyFrozenBytes } instead of a bare list. memory_governance_delete counts only memories it actually deleted: absent ids come back in notFound, failed deletes in failed and failures, and success: false when anything failed. memory_diagnose and memory_heal also handle the lessons category (categories: ["lessons"], dryRun: true to preview) to find and reset older replay-imported lesson fragments pinned against decay.

## Sessions and profile

| Tool | Description |
| - | - |
| memory_sessions | List recent sessions with their status and observation counts. |
| memory_profile | User/project profile with top concepts and file patterns. |
| memory_commit_lookup | Look up the agent session(s) that produced a specific git commit, given its SHA. Returns the commit metadata and linked sessions. |
| memory_commits | List recent commits linked to agent sessions, optionally filtered by branch or repo. |
