---
title: "Sharing"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/sharing.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Sharing."
relates_to:
---

# Sharing

> Source: https://www.agent-memory.dev/docs/sharing.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Sharing.

> Share a project with scoped workspace tokens, use a team feed or sync instances with mesh.

Use a workspace to give each client its own permissions. Use the team feed for updates on one instance or mesh to sync scopes across instances.

## Private and team workspaces

Starting in 0.9.36, a local agent, a cloud worker and a scheduled bot can share a project without sharing the server secret. Workspaces are opt-in. Existing personal memories and team feeds stay separate.

1. Follow the [workspace setup guide](https://github.com/rohitg00/agentmemory/blob/main/docs/workspaces.md#provision-a-client) to register a separate bearer token for each client. Keep tokens out of prompts and source control. The personal server secret alone cannot authorize workspace requests.
2. Use POST /agentmemory/workspace for HTTP or /agentmemory/workspace/mcp for Streamable HTTP MCP. For remote clients, expose only the required workspace routes through an authenticated HTTPS proxy.
3. Verify access with workspace_search. A tool listing alone does not prove access. Always supply a stable project. Omit team for the token owner's private records, or specify a team with a read grant to search only that team.

For example, a worker with read access to the atlas team can pass the following arguments to workspace_search.

```json theme={"dark"}
{"team":"atlas","project":"release","query":"billing"}
```

The workspace connection exposes 14 workspace_* tools. If your client lists memory_* tools, check which connection it selected. See the [workspace tool reference](https://github.com/rohitg00/agentmemory/blob/main/plugin/skills/agentmemory-workspaces/REFERENCE.md).

## Team feed

Set TEAM_MODE=shared, TEAM_ID, and USER_ID in the env; memories are then scoped to (team, user) tuples.

| Surface | What it does |
| - | - |
| memory_team_share / POST /agentmemory/team/share | Share a memory, pattern, or observation (observations also need sessionId) into the team feed, stamped with who shared it and when |
| memory_team_feed / GET /agentmemory/team/feed | Recent shared items across all team members, newest first |
| GET /agentmemory/team/profile | Members seen in the feed with share counts |

Shared text runs through the same secret scrubber as every other write, so API keys, bearer tokens, and credentials embedded in a shared memory or observation are redacted before it reaches the feed. Records received through sharing carry the shared provenance channel, so recall can tell them apart from your own writes.

## Mesh

The mesh syncs data between separate agentmemory instances (memory_mesh_sync, mesh/* routes).

Register a peer with a name and URL via POST /agentmemory/mesh/peers. Peer URLs must be public http or https addresses: localhost, private ranges, and link-local addresses are rejected, including after DNS resolution.

POST /agentmemory/mesh/sync pushes, pulls, or both (direction: "push" | "pull" | "both") against one peer or all of them. Every mesh route requires an explicitly set AGENTMEMORY_SECRET on both peers; the secret agentmemory auto-generates into ~/.agentmemory/secret when none is set does not count, and a request without one gets a 503. Default scopes: memories, actions, semantic, procedural, relations, graph:nodes, graph:edges; peers can narrow scopes and filter by project.

Conflicts resolve last-write-wins on the record timestamp, per record, under a keyed lock. POST /agentmemory/mesh/receive is the inbound half; GET /agentmemory/mesh/export returns the outbound payload. Every register, sync, and receive lands in the audit trail.
