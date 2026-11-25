---
title: "Changelog: Fixed (cont. 18)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 18)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-76.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-78.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 18).

## Fixed (cont. 18)

- Outbound project metadata now requires proven provenance instead of failing open. The basename mapper above still accepted whatever the cache held, so a Claude path slug, a generated session title, a home root, a relative path, a provider's own storage directory, a credential-shaped basename or a provider-owned container path could all become an outbound project label. The privacy decision moves to the OTLP boundary and demands explicit provenance: a usage span's ai.project comes only from a provider-recorded absolute cwd, attribution resolves repositories only from that same trusted cwd and derives its ai.project from the normalized git.repo, and a legacy cached cwd with no provenance fails closed. A relative cwd can never be resolved against the directory that happens to be running sync; Hermes prompt-derived paths, including the legacy Windows Current working directory: messages, stay local grouping labels and never become outbound provenance - a deliberate privacy correction; Goose propagates its own sessions.working_dir field while /sessions/<container> paths are rejected centrally; and provider, model, tool and span-name identifiers are sanitized at serialization, with real routed identifiers still supported. ai.project remains optional, so a receiver must accept an unattributed span; where a trace carries both labels and they differ, the attribution repository basename is authoritative and the provisional usage basename must not be counted as a second project. (#1128)

## Fixed (cont. 19)

- Attribution spans no longer carry the session id in cleartext. codeburn sync push --attribution copied ai.session_id onto session and commit spans even though deriveTraceId(sessionId) already keys both usage and attribution spans, and usage spans never carried the field; it is dropped from both, and the docs now match the wire. This is hygiene rather than a leak - the id existed on the wire only as hash input before attribution shipped - but a receiver that keyed session rows on ai.session_id must key on traceId, the same id usage spans already carry. The join to usage is unchanged, and the local sent-ledger keys still use the session id. (#1073)
- codeburn doctor names Buzz as a launcher instead of showing it as a second Codex tree. Buzz sits on top of Codex, so a Buzz usage parser or a walk of ~/.buzz/.codex as a second Codex home would count the same billed seat twice - but doctor only knew providers, so a nest holding no usage store of its own read as "nothing found". Buzz is now listed as a launcher billed through Codex, with no session count, as is Grok Bot when ~/.grok is the real store, and Codex discovery returns nothing for a home nested under ~/.buzz while a distinct primary Codex home exists. A sole Codex home that does live under .buzz is still counted. Spend stays on the Codex row; no Buzz parser and no rates were added. (#1099)
