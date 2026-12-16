---
title: "Move between machines"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/recipes/move-between-machines.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Move between machines."
relates_to:
---

# Move between machines

> Source: https://www.agent-memory.dev/docs/recipes/move-between-machines.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Move between machines.

> Export memory from one AgentMemory server as JSON and import it into another.

Use this recipe to move memory to a new laptop, from a local server to a team server, or between the file and Redis backends. You export from the old server and import into the new one through the REST API.

The export holds sessions, observations, memories, lessons, and summaries. It does not hold the secret or the server settings.

## 1. Export from the old server

On the old machine, with the server running:

```bash theme={"dark"}
read -r AGENTMEMORY_SECRET < "$HOME/.agentmemory/secret"
curl -fsS -H "Authorization: Bearer $AGENTMEMORY_SECRET" \
  http://localhost:3111/agentmemory/export -o agentmemory-export.json
```

If you set your own AGENTMEMORY_SECRET, use that value instead of the generated file.

Expect: a JSON file with version, sessions, observations, memories, and lessons.

The export can contain everything your agents captured, including tool output. Keep the file private and copy it over an encrypted channel, for example scp.

> [!NOTE]
>
> A store too large for one response returns 413 with oversized: true. Export in pages with ?maxSessions= and ?offset=, and import each page.

## 2. Start the new server

On the new machine, start AgentMemory:

```bash theme={"dark"}
npx -y @agentmemory/agentmemory
```

## 3. Import

The import endpoint expects the export inside an exportData field. This command wraps the file and sends it:

```bash theme={"dark"}
read -r AGENTMEMORY_SECRET < "$HOME/.agentmemory/secret"
jq '{exportData: ., strategy: "merge"}' agentmemory-export.json > agentmemory-import.json
curl -fsS -X POST http://localhost:3111/agentmemory/import \
  -H "Authorization: Bearer $AGENTMEMORY_SECRET" \
  -H "Content-Type: application/json" \
  --data-binary @agentmemory-import.json
```

Expect: a response like this, with your counts:

```json theme={"dark"}
{"memories":6,"observations":16,"sessions":3,"skipped":0,"sourceOmitted":0,"sourceTruncated":0,"strategy":"merge","success":true,"summaries":0}
```

| Strategy | Behavior |
| - | - |
| merge | Write everything, and overwrite records with the same ID. This is the default |
| replace | Clear the target scopes first, then write |
| skip | Keep existing records, and write only new IDs |

Imported records are indexed for search at once. No restart is necessary.

## 4. Verify

```bash theme={"dark"}
curl -fsS -X POST http://localhost:3111/agentmemory/smart-search \
  -H "Authorization: Bearer $AGENTMEMORY_SECRET" \
  -H "Content-Type: application/json" \
  -d '{"query":"<a phrase from one of your memories>","limit":3}'
```

Expect: the memory from the old machine in results.

## Move the whole data directory

To keep everything, including the secret and the settings, stop the server and copy the data directory and ~/.agentmemory instead. See [Where the data lives](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).

After the move, connect your agents on the new machine with npx -y @agentmemory/agentmemory connect <agent>. See [Exports](by-subject/agentmemory-site/docs/agentmemory-site-docs-exports.md) for the full export and import reference.
