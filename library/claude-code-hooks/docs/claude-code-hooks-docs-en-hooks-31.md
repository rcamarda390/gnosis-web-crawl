---
title: "Hooks reference: SessionStart"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: SessionStart."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-30.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-32.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: SessionStart.

## SessionStart

Runs when Claude Code starts a new session or resumes an existing session. Useful for loading development context like existing issues or recent changes to your codebase, or setting up environment variables. For static context that doesn't require a script, use [CLAUDE.md](https://code.claude.com/docs/en/memory.md) instead.

SessionStart runs on every session, so keep these hooks fast. Only type: "command" and type: "mcp_tool" hooks are supported. See MCP tool hook fields for when mcp_tool hooks run.

The matcher value corresponds to how the session was initiated:

| Matcher | When it fires |
| :- | :- |
| startup | New session |
| resume | --resume, --continue, or /resume |
| clear | /clear |
| compact | Auto or manual compaction |
| fork | A new session forked from an existing one: --fork-session with --resume or --continue, the /fork background copy, /branch, or a conversation you [move to the background](https://code.claude.com/docs/en/agent-view.md#from-inside-a-session) |

When you start an interactive session, resume a conversation at launch with --continue or --resume, or run /clear, SessionStart hooks run in the background. You can type right away, and a conversation you resumed appears without waiting for the hooks. Claude's first response still waits for the hooks to finish, so their context reaches Claude.

When you switch conversations with /resume inside a session, the switch waits for the hooks to finish instead. If you run /clear or switch to another conversation while background hooks are still running, nothing they return applies to the session.

The same wait applies at launch, including a resumed session: a prompt you send while SessionStart hooks are still running doesn't reach Claude until they finish.

During either wait, press Esc to take the prompt back into the input without sending it. The hooks keep running.

#### SessionStart input

## SessionStart (cont. 1)

In addition to the common input fields, SessionStart hooks receive source and optionally model, agent_type, and session_title:

| Field | Description |
| :- | :- |
| source | How the session started: "startup" for new sessions, "resume" for resumed sessions, "clear" after /clear, "compact" after compaction, or "fork" for a new session forked from an existing one |
| model | The active model identifier. It can be omitted, for example after /clear or when a session is restored through conversation recovery, so check for the field before reading it |
| agent_type | The agent name, present when you start Claude Code with claude --agent <name> |
| session_title | The session's custom title, present when one is set, for example with --name, /rename, a hook's sessionTitle output, or the Agent SDK's renameSession(). A hook that emits sessionTitle can check this field first to avoid overwriting an existing custom title |

A session you haven't named can still have a [generated title](https://code.claude.com/docs/en/sessions.md#name-your-sessions). That title isn't a custom title and doesn't appear in session_title.

When source is "resume" or "fork" and the transcript contains at least one response from Claude, SessionStart hooks also receive the four fields below. Your hook can use them to report what resuming a stale conversation costs before the first request, for example in a systemMessage. These fields require Claude Code v2.1.251 or later.
