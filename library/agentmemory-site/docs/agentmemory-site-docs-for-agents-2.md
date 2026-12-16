---
title: "For AI agents: 4. Connect yourself"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/for-agents.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use For AI agents: 4. Connect yourself."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-for-agents.md
---

# For AI agents

> Source: https://www.agent-memory.dev/docs/for-agents.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use For AI agents: 4. Connect yourself.

## 4. Connect yourself

For a plugin or extension, follow the client guide from step 2. Ask the user to review the source and permissions before granting trust. If the installer runs inside the client, give the user those commands. Reload the client and go directly to step 5.

For an adapter, run connect with the name from step 2.

```bash theme={"dark"}
npx -y @agentmemory/agentmemory@latest connect <agent>
```

For automatic capture in a supported agent, choose this form instead when the user wants hooks.

```bash theme={"dark"}
npx -y @agentmemory/agentmemory@latest connect <agent> --with-hooks
```

Expect: the command reports what it changed. It backs up each file before it changes it.

Your agent loads new MCP servers only after a restart or reload. Tell the user to restart the agent, or to run its MCP reload command if it has one.

## 5. Verify one save and recall

On an existing or shared server, search for a known decision and skip writes unless the user approved them. For a disposable test, generate a fresh marker. Use the same marker and project for both calls.

```bash theme={"dark"}
marker=$(node -p "require('node:crypto').randomBytes(8).toString('hex')")
printf '%s\n' "$marker"
```

With personal MCP tools, substitute the marker value for <marker>. Call memory_save and record the returned ID.

```json theme={"dark"}
{"content":"<marker> Project test command is pytest -q","type":"workflow","project":"agentmemory-setup"}
```

Call memory_recall in a fresh session without supplying the command or ID.

```json theme={"dark"}
{"query":"<marker>","project":"agentmemory-setup","targetLayer":"memory"}
```

Expect: the result includes the original ID and command. A similar phrase from an older run does not count.

### REST fallback

If the client needs a restart, test the local server in the same shell that generated the marker. This example uses the default local secret. Keep shell tracing off.

```bash theme={"dark"}
secret=$(cat "$HOME/.agentmemory/secret")
printf 'Authorization: Bearer %s\n' "$secret" | curl -fsS -H @- \
  -H 'Content-Type: application/json' http://localhost:3111/agentmemory/remember \
  -d '{"content":"'"$marker"' Project test command is pytest -q","type":"workflow","project":"agentmemory-setup"}'

printf 'Authorization: Bearer %s\n' "$secret" | curl -fsS -H @- \
  -H 'Content-Type: application/json' http://localhost:3111/agentmemory/smart-search \
  -d '{"query":"'"$marker"'","project":"agentmemory-setup","targetLayer":"memory","limit":3}'
unset secret
```

Expect: the first response contains memory.id. Find the same ID in the second response as results[].obsId. This verifies the server. Report client verification as pending until the [MCP handoff](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md) succeeds.

## 6. Report

Tell the user:

* The AgentMemory version and that the server runs on http://localhost:3111.
* The viewer URL: http://localhost:3113.
* The agent you connected, the exact setup command, and if a restart is still necessary.
* The result of the save and recall check, with the memory ID.
* Which providers, if any, were already configured. Keyword recall works without a provider. Link to [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md) for providers.

## Next steps for the user

* [Quickstart](by-subject/agentmemory-site/docs/agentmemory-site-docs-quickstart.md) for the same steps done by hand.
* [Connectors](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md) for agent-specific capture setup.
* [Recipes](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-overview.md) for a team server, fully local models, Docker, and moving to a new machine.
