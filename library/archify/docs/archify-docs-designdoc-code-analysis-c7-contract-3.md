---
title: "C7 implementation contract: External diagnostic"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-c7-contract.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 implementation contract: External diagnostic."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-contract.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-contract-2.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-contract-4.md
---

# C7 implementation contract

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-c7-contract.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 implementation contract: External diagnostic.

## External diagnostic

Existing fields remain. Lint uses dimension: "conventions", code: "conventions/<tool-slug>"; AI uses dimension: "external-review", code: "external/<tool-slug>". Slugs fit the existing lowercase-letter/hyphen code contract. confidence: null. message retains source text. evidence need not fabricate threshold. subject has primary { file?, line?, endLine?, column?, endColumn? } only when a primary location is available, and optional locations for citations. A related location is readable context, not an inferred primary. All normalized columns are UTF-16, 1-based, end-exclusive. Whole-file/unknown positions are not invented line ranges.

diagnostic.external = { sourceId, tool, ruleId: string|null, originalSeverity: string|number|null, severityDefaulted?: boolean, helpUri?: string, reportPointer, identityRevision, fingerprint?: string, binding: "verified"|"unverified"|"changed", reviewDigest: sha256, locations: [{file,line?,endLine?,column?,endColumn?,role?}], origin?: object, suggestions?: string[] }. SARIF locations explicitly use role: "primary"|"related"; optional roles preserve existing tasks and other formats. origin carries AI comment id/url/commit/diff side/native location, toolComponent: {name,guid?,version?} for SARIF and notebook cell metadata where applicable. Source suppressions are counted and preserved as source context, not copied into local baseline acceptance.

## External diagnostic (cont. 1)

Importer assigns versioned stable ids (CONV- / EXT- + 12 hex) and standard source-only evidenceDigest. Prefer upstream fingerprints when usable; fallback anchors use source context. Identity must distinguish repeated occurrences and SARIF rule components: removing one occurrence must not transfer its acceptance to another, and two extensions' results must not be collapsed merely because their local rule ids/messages agree. Metadata changes alter reviewDigest, not the source-only evidenceDigest. Reimport does not append duplicate findings. Different configured sources remain distinct. An identity-algorithm revision can change ids and make earlier baselines/comparisons require review; do not migrate acceptance by occurrence order.

The follow-up SARIF adapter/identity revisions are 2; ESLint, Ruff and GitHub review remain at 1. Partial fingerprints combine all named contributors in sorted order with captured source/column anchors rather than treating one partial value as unique. Complete fingerprints retain the producer's identity assertion. Rule-component provenance participates in deduplication, identity and the reviewed claim; normalized SARIF locations also participate in the claim digest. Old SARIF acceptance is not automatically migrated to revision-2 ids.

Same-name components without GUIDs remain explicitly ambiguous: their provenance also records an index and identityAmbiguous, coverage becomes partial, and the claim digest binds that report's SHA. A changed report therefore requires re-review in this specific ambiguous case rather than inheriting acceptance by slot. Ordinary unambiguous sources still do not use changing report bytes as a claim-equivalence key.
