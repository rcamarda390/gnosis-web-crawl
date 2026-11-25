---
title: "Copilot: JetBrains IDEs (IntelliJ, PyCharm, …)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Copilot: JetBrains IDEs (IntelliJ, PyCharm, …)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-6.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-8.md
---

# Copilot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Copilot: JetBrains IDEs (IntelliJ, PyCharm, …).

## JetBrains IDEs (IntelliJ, PyCharm, …)

The JetBrains Copilot plugin does not write to any of the VS Code or CLI
locations above. It persists chat/agent sessions under the shared GitHub Copilot
config root, in one store directory per session store:

```
~/.config/github-copilot/<ide>/<kind>/<storeId>/
  copilot-*-nitrite.db     # Nitrite (H2 MVStore) — the session content
  blobs/
```

<ide> is a per-IDE dir (iu for IntelliJ IDEA Ultimate, intellij for the
community edition, PyCharm2025.2, …). <kind> ∈ chat-agent-sessions,
chat-sessions, chat-edit-sessions (agent / ask / edit mode). The root follows
XDG rules: $XDG_CONFIG_HOME/github-copilot when set, else
~/.config/github-copilot (macOS / Linux) or %LOCALAPPDATA%\github-copilot
(Windows).

Not available on the Linux Snap build. ~/.config/github-copilot also
holds the Copilot OAuth credential files (hosts.json, apps.json) directly
under that root, alongside the per-IDE nitrite stores at a variable
<ide>/<kind>/<storeId>/ depth. The strict-confinement snap's personal-files
grant is a fixed list of literal paths, so it cannot reach the variable-depth
.db files without also granting the credential files sitting beside them.
JetBrains Copilot sessions are therefore not discovered when CodeBurn runs as
a snap; every other Copilot source (CLI, VS Code core chat, VS Code extension
transcripts, OTel) is unaffected.

Storage: the Nitrite .db. An H2 MVStore file (header
H:2,block:9,…format:3) of Java-serialized Nitrite documents (NtAgentSession,
NtAgentTurn). It is read as latin1 (byte-offset-stable, lossless) and scanned
— no Java deserializer, no new deps, and it is not SQLite so node:sqlite is
not used. Each assistant reply is a {"__first__":{"type":"Subgraph",…}} blob.
extractResponseText recovers the reply by unescaping one level at a time and,
at the first depth where the record markers appear bare, reading the reply
structurally (the payload is parsed as a delimited JSON-string literal, so a
reply containing its own quotes is never truncated).

## JetBrains IDEs (IntelliJ, PyCharm, …) (cont. 1)

Two turn shapes, both handled (a blob is one or the other — verified across
every observed store that they never coexist):

- Ask mode — the reply is a Markdown record's text.
- Agent / plan mode (agent sessions, /plan …, e.g. in PyCharm) — the reply
  is the reply field of an AgentRound record; here the Markdown records
  hold the *user's* prompt instead. The mode is decided by the presence of an
  AgentRound record, and only its reply is read — so an agent turn with an
  empty reply (a failed turn or a pure tool-call round) is billed $0 rather
  than falling back to the prompt. A multi-round blob contributes every non-empty
  round's reply.

Sidecar records that plan/agent mode also writes — Thinking (chain-of-thought),
PendingChanges (proposed code diff, stored under content not data),
AskQuestion, Notification, SubTurn, and file-read text results — are
not billable assistant output and are deliberately skipped. User prompts are
the simpler {"<uuid>":{"type":"Value",…}} value-maps.

Old plugin format (≤1.5.x, e.g. 1.5.59-243). Older plugins do not write
per-turn __first__/Subgraph blobs at all — they store the whole session as ONE
binary-framed outer Nitrite document of UUID-keyed Value entries, with the
AgentRound records one escaping level deeper. When the Subgraph scan finds no
turns but the raw file contains AgentRound text, a fallback locates that outer
document (extractJetBrainsDbTurns), runs it through the same
extractResponseText depth-unescape, and emits one session-level call per
document (all rounds' replies joined). Cost and tokens are correct; only the
per-turn call-count granularity is coarser than the new format — an accepted
tradeoff for legacy data. The fallback is gated on the new-format scan yielding
nothing, so current sessions are never affected or double-counted.
