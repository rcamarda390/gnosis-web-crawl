---
title: "Update and delete memories"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/update-memories.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Update and delete memories."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-update-memories-2.md
---

# Update and delete memories

> Source: https://www.agent-memory.dev/docs/guides/update-memories.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Update and delete memories.

> How agentmemory versions a memory instead of editing it in place, what happens when you save similar text again, and how to delete.
agentmemory never changes a saved memory in place. A change makes a new version. The old version stays in storage as history, and it leaves both search indexes, so recall returns only the latest version.

## Edit a memory

Use one of these:
\* \*\*Viewer.\*\* Open the memory, edit the text or the type, and confirm. The viewer shows a diff and saves the change as the next version.
\* \*\*REST.\*\* POST /agentmemory/evolve with memoryId, newContent, and optional newTitle and newType.
```bash theme={"dark"}
curl -sS http://localhost:3111/agentmemory/evolve \
-H "Authorization: Bearer $AGENTMEMORY\_SECRET" \
-H 'Content-Type: application/json' \
-d '{"memoryId":"mem\_replace\_with\_id","newContent":"Charge requests need an idempotency key and a currency code."}'
```
The new version gets a new id and version plus 1. Its parentId and supersedes point at the old version. The old version gets isLatest: false.
| Response | Meaning |
| - | - |
| 200 | The new version is saved |
| 404 | No memory has that id |
| 409 | That id is an old version. Edit the latest version |
| 400 | Missing or invalid input, or nothing changed |
There is no MCP tool for this edit. An agent with MCP only can save the corrected text again, as described below.

## Save similar text again

memory\_save and POST /agentmemory/remember compare the new text with existing latest memories. If the word overlap with one of them is above 0.7, the new memory replaces it:
\* The new memory is version N+1 and lists the old id in supersedes.
\* The old memory gets isLatest: false and leaves search.
The comparison skips a memory that has a different agentId. It skips a memory in a different project only when both memories have a project. A save without a project can replace a memory of any project, and a memory without a project can be replaced by a save from any project.
When the best overlap is between 0.4 and 0.7, nothing is replaced. The response then has a similarTo field with the id, title, and score of the close memory. Use it to decide whether to edit or delete that memory.
> [!WARNING]
>
> Two different facts with mostly the same words can replace each other. Keep each memory about one subject, and use different wording for different facts.
Lessons work differently. Saving the same lesson content again makes the existing lesson stronger. See [/lesson](by-subject/agentmemory-site/docs/agentmemory-site-docs-skills.md).

## Delete a memory

| Surface | Use it to |
| - | - |
| memory\_governance\_delete (MCP) or governance/memories (REST) | Delete memory ids and record a reason in the audit trail |
| POST /agentmemory/forget with memoryId | Delete one memory |
| POST /agentmemory/forget with sessionId | Delete a session with its observations and summary |
| POST /agentmemory/forget with sessionId and observationIds | Delete some observations of a session |
| governance/bulk-delete | Delete by filter. Run it with dryRun: true first |
| /forget skill | Show matching memories, ask, then delete |
A delete removes the record and its search index entries. It deletes one id. Earlier versions of an edited memory are separate records with their own ids, so delete them too if you want the history gone. The response lists deleted, notFound, and failed. See [Governance](by-subject/agentmemory-site/docs/agentmemory-site-docs-governance.md).
To remove a lesson, use memory\_lesson\_delete or POST /agentmemory/lessons/delete.
