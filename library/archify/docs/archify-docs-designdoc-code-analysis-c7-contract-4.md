---
title: "C7 implementation contract: Integration and review lifecycle"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-c7-contract.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 implementation contract: Integration and review lifecycle."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-contract.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-contract-3.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-contract-5.md
---

# C7 implementation contract

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-c7-contract.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 implementation contract: Integration and review lifecycle.

## Integration and review lifecycle

Imported diagnostics merge after internal evaluation; counts are recalculated and the combined findings validated. Sources/evidence travel through CLI/page/task paths. External ids are not reassigned through internal assignIds. Relevant external codes are added to rules and ruleVersions using their source adapter revision. Existing defaults retain internal analysis when no external config is present.

Baseline entries gain optional externalReviewDigest. Acceptance for external findings requires recorded source evidence plus matching reviewDigest; missing digest or binding=changed remains open/review-needed. Explicit reason may accept a source-unverified report when the user reviewed its captured current evidence; that never upgrades report binding or comparison completeness. Missing external metadata in an old baseline must not silently accept a new external finding. Existing internal baseline semantics stay compatible.

Before the review-requested, user-approved default change, omitted severity meant source. Existing source-mode lint baselines require re-review when moved to the new warning default: severity policy participates in importSettingsDigest and reviewDigest, even when source/finding identity is unchanged. Explicit source retains the previous mode. Comparisons across source/warning policies are incomparable, and --new-only with such a comparison is rejected rather than treating the mapping change as a fix. AI remains warning in both configurations.

Comparability compares external source set, tool/version, configDigest, coverage/scope/completeness, binding, adapter/identity revisions. Report hash changing is provenance, not automatically settings changed. Missing source, failed/partial/unknown scope or source binding cannot imply fixed. Attach source-qualified reasons and likelyCause to disappeared external findings. Keep internal results when an external source is unknown. externalEvidence must be included when determining current available files.

## Integration and review lifecycle (cont. 1)

Tasks explicitly project external fields, primary and related positions, snippets, source-only hashes, and report binding. Commands come only from explicit manifest metadata; otherwise task instructs regenerating the external report with original settings and importing it again, with unknown commands listed toConfirm. Never present raw Archify-only reanalysis as rerunning lint. JSON and Markdown are generated from one task document.

Task locations retain optional primary/related roles. Related excerpts contribute to scope.read, but do not authorize changes through scope.modify; a related-only result asks the agent to confirm its primary location and modification scope first.
