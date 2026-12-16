---
title: "AgentMemory for Orca"
category: agents
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/agents/orca.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory for Orca."
relates_to:
---

# AgentMemory for Orca

> Source: https://www.agent-memory.dev/agents/orca.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory for Orca.

Use the Orca sidebar to search, save and send project memories. Keep tool capture off for agents that already record their work.

## Start the local server

Run once with Node.js 20 or newer. Skip this if AgentMemory is already running.

```
npx -y @agentmemory/agentmemory@latest
```

## Connect Orca

Review the sidebar plugin permissions before approving the install.

```
orca plugin install https://github.com/rohitg00/agentmemory/tree/main/integrations/orca
```

## Verify

Open the AgentMemory sidebar in Orca. Save a test note for the current workspace, refresh and search for that note.

[Setup guide](by-subject/agentmemory-site/agents/agentmemory-site-agents-orca.md) · [Client documentation](https://github.com/rohitg00/agentmemory/tree/main/integrations/orca) · [All agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)
