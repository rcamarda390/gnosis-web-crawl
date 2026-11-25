---
title: "Changelog: Internal (cont. 2)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Internal (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-48.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-50.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Internal (cont. 2).

## Internal (cont. 2)

- Two payload comparisons ignore the wall-clock fields the new liveSessions block carries. The menubar parity test builds the payload twice over one warm cache and expects a match, and idleSeconds differs by one across a second boundary, so stableShape now zeroes it the way it already blanks the generated stamp. The upgrade-path check comparing a payload built with and without workers strips liveSessions outright, since idleSeconds and lastActivityAt differ between the two invocations by design. (#1238, #1245)
- An overridden Claude home is a strict credential-source boundary. Isolated tests and sandboxed probes no longer fall through to the operator's login Keychain, while normal file-then-Keychain discovery is unchanged when no override is active. (#1172) Thanks @avs-io.

## Added

- codeburn sync push sends additive CB-3 usage-span fields from the Teams boundary spec section 7. Every new attribute is optional and emitted only when its value is proven, so a receiver ignoring unknown attributes loses nothing. Sessions with provider-recorded lineage (the #1140 field) now carry ai.work_unit_id (deriveTraceId of the root session, the same derivation trace ids already use, resolved by the #1145 work-unit resolver), ai.session_role (root|child), and ai.lineage_evidence (provider-recorded) - all three or none, never inferred, and a child whose parent is out of range, ambiguous, or cyclic fails closed with none of the three. Cache tokens ride as ai.cache_read_tokens / ai.cache_write_tokens, billable-consistent with ai.input_tokens via the display layer's max-of-both-vocabularies convention, each sent only when non-zero. ai.call_count and ai.session_duration_ms describe the span's session (span count, and last-minus-first provider-recorded event time, omitted when either timestamp is missing or unordered). ai.subscription_covered reports the plan/proxy-path machinery's decision and is omitted when it cannot decide (no plan match and no cwd to proxy-check). Each export batch also carries a codeburn.coverage_through resource attribute with the ISO date the local corpus is complete through, stamped only when a complete parse finalized the daily-cache watermark. Span ids, trace ids, and ledger keys are unchanged, so nothing re-sends; new string values pass the same #1128 serialization sanitizers, with the lineage trio falling together if any value fails. sync push --dry-run stays zero-push and now reports how many spans carry lineage, cache tokens, and each subscription_covered verdict plus the coverage watermark, and the field disclosure in docs/sync/README.md (which also back-fills the previously undocumented ai.speed and ai.cost_estimated) and docs/sync/DEVELOPER.md lists every new attribute. Implements slice CB-3 of the CodeBurn main/Teams boundary spec (CODEBURN-MAIN-TEAMS-BOUNDARY-v0.1). (#1135, #1140)
