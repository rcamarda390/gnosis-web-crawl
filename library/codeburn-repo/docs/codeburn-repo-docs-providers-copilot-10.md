---
title: "Copilot: GitHub Enterprise Cloud hosts (*.ghe.com)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Copilot: GitHub Enterprise Cloud hosts (*.ghe.com)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-9.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-11.md
---

# Copilot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Copilot: GitHub Enterprise Cloud hosts (*.ghe.com).

## GitHub Enterprise Cloud hosts (*.ghe.com)

The endpoint is not fixed to dotcom. GitHub Enterprise Cloud with data
residency puts an enterprise on its own hostname, <tenant>.ghe.com, whose API
lives at api.<tenant>.ghe.com, and a token minted there is not valid on
api.github.com. So a credential carries the host it was read from —
hosts.json is keyed by host, and newer apps.json files key by
<host>:<app id> — and the request goes to
https://api.<tenant>.ghe.com/copilot_internal/user for an enterprise host and
to https://api.github.com/copilot_internal/user for github.com or for a
source that genuinely carries none (an app-name apps.json key, an
environment token with no GH_HOST, a gh login with no hosts.yml entry, a
pasted token saved before the host field existed). Every menubar rung can name
a tenant: the credential files are keyed by host, the environment rung reads
GH_HOST, the gh rung reads gh's hosts.yml, and the pasted rung saves the
host beside the token (#1306). The token and the host
always come from the same entry: with several hosts signed in, github.com
wins, otherwise the first .ghe.com tenant in sorted order, so the pick is
stable across reads; with exactly one, that host is used. A host neither rule
can address — a self-hosted GitHub Enterprise Server install, which CodeBurn
does not support — fails with a message naming that host rather than falling
back to api.github.com, because dotcom would reject the credential anyway and
must never receive it. Every host source is untrusted text, GH_HOST, gh's
hosts.yml keys and the pasted host included: the normalized host is
character-validated before any URL is built, because a value like
evil.com?.ghe.com passes the .ghe.com suffix check but would build a URL
whose host is api.evil.com and hand it the Authorization header.
Unreachable-host and HTTP failures name the host tried,
so the symptom is no longer a bare "Temporarily unavailable". Settings shows
which host answered in the Copilot connection row. CopilotHostEndpoint

## GitHub Enterprise Cloud hosts (*.ghe.com) (cont. 1)

(macOS) and the exported helpers in src/quota/copilot.ts (CLI) hold the
derivation and the host pick.

## Caching

None for the JSONL sources. The OTel and session-store sources use the durable cache (see above).

## Deduplication

Legacy JSONL and transcript sessions dedupe per messageId. Core chat sessions dedupe per copilot-chatsession:<sessionId>:<requestId>, and are not discovered when an OTel source is present. Session-store rows dedupe per copilot-store:<sessionId>:<rowId>:<hash> (the hash covers created_at, token counts, and model, so a same-path DB reset reusing AUTOINCREMENT ids cannot alias a different request onto a cached key); shutdown rollups per copilot:<sessionId>:shutdown:<model>:<n>, with serve-time residuals synthesized (never cached) under copilot:<sessionId>:shutdown-residual:<model>:<leg>. JetBrains .db turns dedupe per copilot:jb:<conversationId>:<turnIndex> (a per-conversation index, plus reply-content dedup within each conversation). These sources otherwise touch disjoint locations from the VS Code / CLI sources.

If a workspace hash contains at least one chatSessions/*.jsonl or flat chatSessions/*.json file, the provider skips that hash's legacy GitHub.copilot-chat/transcripts/ directory. The core chat session journal is the modern token-bearing source for the same conversations, so reading both would inflate call counts.

## Model inference

Copilot does not always tag the model on each message. The parser infers it from the tool-call ID prefix:

| Prefix | Inferred model family |
|---|---|
| toolu_bdrk_, toolu_vrtx_, tooluse_, toolu_ | Anthropic |
| call_ | OpenAI |

See copilot.ts:176-213.
