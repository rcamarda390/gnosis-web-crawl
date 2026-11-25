---
title: "Copilot: JetBrains IDEs (IntelliJ, PyCharm, …) (cont. 2)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Copilot: JetBrains IDEs (IntelliJ, PyCharm, …) (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-7.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-9.md
---

# Copilot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Copilot: JetBrains IDEs (IntelliJ, PyCharm, …) (cont. 2).

## JetBrains IDEs (IntelliJ, PyCharm, …) (cont. 2)

(Store dirs may also contain a legacy 00000000000.xd Xodus log from older
plugin versions. On every installation observed it is either empty or shadowed
by the .db, so CodeBurn reads only the .db. If a real .xd-only session ever
surfaces, add a reader with a captured fixture.)

## JetBrains IDEs (IntelliJ, PyCharm, …) (cont. 3)

- No token accounting. No store records token counts. Output tokens are
  estimated from the reply text via estimateTokens (CHARS_PER_TOKEN = 4,
  as for Cursor and legacy Copilot JSONL); input tokens are 0; every JetBrains
  call is marked costIsEstimated: true.
- Errored turns. A failed generation ("Sorry, an error occurred …") is stored
  as an assistant blob with an error status and no reply text; it is detected and
  billed $0 (not conflated with an empty success). In agent mode a failed turn
  has an empty AgentRound reply — the parser does not fall back to the prompt
  Markdown, so the user's words are never billed as the assistant's output.
- Per-turn model. The model varies per turn within one .db. It is recovered
  from inside the assistant blob when present, else a store-wide default, else a
  generic Copilot bucket. Dotted Claude names are normalised to canonical ids
  (claude-opus-4.5 → claude-opus-4-5); GPT/Gemini names kept verbatim.
- Duplicates. The store keeps several byte-copies of each reply (original,
  lowercased, revisions); assistant turns are de-duplicated by reply content.
- One .db holds many chat tabs. A single store .db contains multiple
  conversations, each with an internal GUID and an evolving title
  (New Agent Session → auto-name → final title). CodeBurn recovers the
  GUID → title map (extractJetBrainsConversations, keeping the latest
  non-default title), attributes each turn to the nearest preceding conversation
  GUID, and emits one session per conversation (not one per .db). Reply
  content is de-duplicated per conversation.
- Project. Resolved in three tiers, most authoritative first:
  1. projectName field (plugin 1.12+). Recent plugins serialize the repo
     label directly on the session doc (extractJetBrainsProjectName) — the
     JetBrains analogue of the OTel source's github.copilot.git.repository.
     Cross-kind join: the billable turns live in chat-agent-sessions, but

## JetBrains IDEs (IntelliJ, PyCharm, …) (cont. 4)

     the projectName is usually written only into the sibling
     chat-sessions / chat-edit-sessions store. Discovery
     (resolveJetBrainsProjectNames) joins them by store id so the agent
     session inherits the label from whichever store recorded it. Read
     length-prefixed (Java TC_STRING) so an embedded quote/newline can't
     truncate it.
  2. .git walk-up (older plugins / no projectName). For each file://
     URI a chat referenced, walk UP the real filesystem to the nearest ancestor
     containing a .git and use that repo's basename (e.g. pinot).
  3. copilot-jetbrains bucket when neither signal exists (chat referenced
     no files and no projectName was recorded, or the repo no longer exists on
     disk).

  The conversation title is a chat-thread name, NOT a project — it is the
  session label (userMessage) and deliberately kept out of project so it does
  not pollute the By-Project view. Note that bg-agent-sessions/ (a newer kind
  dir holding copilot-agent-snapshots.db / copilot-session-metadata.db) is
  not scanned: those DBs carry file snapshots and metadata, not billable
  turns, and the same session's turns are already read from
  chat-agent-sessions.
- Override the root with CODEBURN_COPILOT_JETBRAINS_DIR.

## Live quota (Copilot subscription)

Separate from the log parser above: the macOS menubar reads live quota from
GET https://api.github.com/copilot_internal/user with a GitHub token — or from
the tenant's own host on GitHub Enterprise Cloud, see below. Usage tracking
never needs this token; only the quota bars do.

mac/Sources/CodeBurnMenubar/Data/CopilotSubscriptionService.swift walks an
ordered, read-only chain and takes the first token it finds. Every rung
tolerates an absent, locked, or malformed source and falls through:
