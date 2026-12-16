---
title: "OpenCode: What the capture plugin does"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/opencode.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use OpenCode: What the capture plugin does."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-opencode.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-opencode-3.md
---

# OpenCode

> Source: https://www.agent-memory.dev/docs/integrations/opencode.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenCode: What the capture plugin does.

## What the capture plugin does

On OpenCode 1.x, the plugin registers 22 hooks over the OpenCode SDK, covering session lifecycle (session.created, session.idle, session.compacted, session.deleted, session.error), messages (chat.message, message.updated, message.removed), tool parts (message.part.updated for subtasks, tool completions, tool errors, reasoning, patches, retries), permissions, todos, executed commands, and model parameters. On OpenCode 2.x the same ground is covered through ctx.event.subscribe(), ctx.tool.hook(), and ctx.session.hook() instead of a flat hooks object; what gets captured is the same on both (the exact hook-to-hook correspondence is in plugin/opencode/README.md). Everything posts to the REST API as observations.

Project attribution is per-session: one OpenCode process spanning several repositories files each session under its own project, resolved from each session's directory (git toplevel basename, or the directory name when it is not a git repo). Set AGENTMEMORY_PROJECT_NAME to override this and pin every session to one project name; the plugin reads it first, matching the Claude Code hooks, so setting the same value across agents puts their sessions in one shared memory scope.

Instead of a memory file, OpenCode gets direct injection on every model call. On 1.x, experimental.chat.system.transform fires before each LLM call; on 2.x, ctx.session.hook("context") does the same job. Both push two layers into the system prompt:

1. Memory context from POST /context, together with agentmemory usage instructions. The hook also fires on tool continuations within one turn, so the request itself is cached: at most one /context call per prompt, reused for the rest of that turn. A new prompt clears the cache.
2. File enrichment from POST /enrich on every file-touching turn, batching the files stashed by the pre-tool-use, file-edited, and file-part hooks.

## What the capture plugin does (cont. 1)

There is no MEMORY.md intermediary, so context is never stale. When a run finishes, the plugin requests a summary: on 2.x that is session.execution.succeeded, on 1.x it is the session going idle. The plugin calls the consolidation pipeline on session delete, mirroring Claude Code's CONSOLIDATION_ENABLED=true behavior.

Slash commands: /recall <query> searches past observations and lessons, /remember <text> saves an insight.
