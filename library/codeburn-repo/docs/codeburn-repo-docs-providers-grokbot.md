---
title: "Grok Bot"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/grokbot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Grok Bot."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-grokbot-2.md
---

# Grok Bot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/grokbot.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Grok Bot.

Grok Bot, xAI's Electron desktop agent app (bundle id com.anysphere.sand). Not Grok Build, xAI's coding CLI — that is the separate [grok](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-grok.md) provider.

Mapped against app version 0.30.0. The app self-updates, so the parser ignores unknown entry kinds and unknown fields rather than rejecting a file.

- Source: src/providers/grokbot.ts
- Loading: eager (src/providers/index.ts)
- Test: tests/providers/grokbot.test.ts

## Where it reads from

$CODEBURN_GROKBOT_DIR, else the app's Electron userData directory:

| Platform | Path |
| --- | --- |
| macOS | ~/Library/Application Support/Grok Bot/sand-client-persistence |
| Windows | %APPDATA%\Grok Bot\sand-client-persistence |
| Linux | ~/.config/Grok Bot/sand-client-persistence |

Not ~/.grokbot. That directory is the app's $SAND_DATA_ROOT (marked by .grokbot-data-root-v1) and holds the host process, the local exec daemon, settings, secrets and content-addressed runtime binaries. Its agents/<uuid>/store.db tables are empty on 0.30 and search-index.db has no rows: the authoritative agent store lives on the remote box at /home/box/sand-data/agents/<id>/store.db, and nothing in ~/.grokbot carries usage.

## Storage format

JSON. Each file in sand-client-persistence is one client slice, named base32(sliceKey).blob (RFC 4648, lowercase, unpadded) and containing {"schemaVersion":N,"value":…}. Two slices matter:

- sand.client.slice.account.<accountSlot>.roster.last-roster — value.rows[], one row per bot, with id, name ("Reddit Bot", "HN Reviewer"), avatar, unread state and path.
- sand.client.slice.account.<accountSlot>.transcript.replicas.<agentId> — value.entries[], the transcript.

Transcript entry kinds: message (role user/assistant, content, optional fromAgent/toAgent for bot-to-bot), send-message (the bot's own output, message.type text/widget/attachment/user-form/…, optional wake), event (event.type: "automation-changed" with automationName — the Routines feature), user-attachment. Timestamps are timestampMs, ms since the epoch, UTC.

## Sessions and projects

Grok Bot has no projects and no session ids: work is organised as named bots, one per agentId, each with a chat thread, an attached browser screen and scheduled Routines. One transcript replica is one CodeBurn session, sessionId is the agentId, and the bot's roster name is used as both project and agentName so the report groups by bot. A bot missing from the roster falls back to its agentId.

One call is one requestId — the app stamps a prompt and every message the bot emits in reply with the same id.

Routine runs are not human turns. A send-message carries wake (background-revival, handoff-resume, agent) when the bot woke on its own, and a message carrying fromAgent came from another bot rather than from the person. A request with no bare user message is emitted with an empty userMessage, so the task classifier never reads a scheduled run as something someone asked for.

## Token model

Estimated, always. The local mirror records no token counts, no cost and no model id — a deep scan of every entry field finds no usage, *Tokens, cost or model anywhere, and the same holds for every other slice, for search-index.db and for every file under ~/.grokbot. Input is estimated from the text of the message entries in a request (the person's prompt, plus anything another bot sent in), output from the send-message content, both through the repo's shared CHARS_PER_TOKEN. Cache-read, cache-creation and reasoning tokens are all zero; there is nothing to read them from. Every call sets costIsEstimated: true, and the provider is deliberately left out of the provider-name list in providerCallToCachedCall (src/parser.ts:2571) that carries a tool's own metered cost through the cache, so the cost is recomputed from the estimated tokens.

The replica is a window, not an archive. The app keeps roughly the last 200 entries per bot locally. A lifetime total covers what is still mirrored, not the bot's whole history.

No tool calls and no bash commands. The bots drive a browser and a sandbox shell, but no tool-call or command record reaches this machine — tools and bashCommands are always empty.
