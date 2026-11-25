---
title: "C7 implementation contract: Configuration"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-c7-contract.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 implementation contract: Configuration."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-contract.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-contract-3.md
---

# C7 implementation contract

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-c7-contract.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 implementation contract: Configuration.

## Configuration

config.external = { sources: [...] } is optional and uses the default "warning" cap. The optional severity: "source" is an explicit opt-in. Each source has { id, format, file, pathBase?, pathMappings?, tool?, manifest?, author? }. Formats: eslint, ruff, sarif, github-review. id is stable, unique and user configured; source labels must distinguish different ids even when tool/version are the same. file/pathBase/manifest file paths resolve relative to the analyzed root. Manifest scope.files and files keys are always repository-relative, independent of the producer's pathBase. pathMappings is an optional array of { from, to } for an explicit producer-root to repository-root mapping. Manifest may be an object or a JSON file path. author selects GitHub root comments while retaining replies as context.

Manifest shape: { schema_version: 1, toolVersion?, configDigest?, scope?: { files: string[], complete: boolean }, files?: { [repoRelativePath]: sha256 }, command?, exitCode? }. Generated-time source hashes bind a report; importing and hashing today's source does not establish the report's freshness. No lint command is executed by an import. Default severity policy warning caps lint errors at warning while retaining warning/info. Explicit source preserves normalized source levels and can produce red open findings or fail --fail-on error. originalSeverity retains the producer value in either mode. AI review is always warning. Missing source severity defaults to warning and is recorded as defaulted. External confidence is null, not an invented score.

## Configuration (cont. 1)

The CLI's default gate remains --fail-on warning, so default-capped lint warnings can still fail a normal check. An otherwise clean run with only imported source errors can pass --fail-on error under the warning default. Native severity and the existing accepted-error indication are unchanged: the latter still includes explicit source-mode external errors. Restricting that indication to internal structural errors is outside this default-mapping change.

## Import API and result

lib/external.mjs exports importExternal({ root, config, facts }) -> { diagnostics, sources, evidenceFiles } (sync to match the current synchronous analysis pipeline). Missing config returns three empty arrays. Configured missing/malformed reports fail with DiagnosticError and precise actionable evidence. Supported partial input remains visible with partial coverage. Never infer a successful complete scan from zero results.

sources entries contain { id, code, format, tool, toolVersion: string|null, adapterRevision, identityRevision, reportSha256, configDigest: string|null, severityPolicy, importSettingsDigest, status: "imported"|"partial", coverage: { files: string[], complete: boolean|null }, binding: "verified"|"unverified"|"changed", suppressed: number, notices: [{code,message}], sourceHashes?, command?, reportFile? }. Adapter/identity revisions are positive versioned integers, not a permanent value of 1. sourceHashes retains generation-time raw-byte assertions. Multiple SARIF runs have distinct deterministic source ids derived from the configured source id (and recorded as such on findings). Source lists and path arrays are deterministic.

evidenceFiles captures only repository files absent from facts: [{ path, sourceText, sha256 }]. Root integration stores this optional array as findings.externalEvidence, source contexts as findings.analysis.external. Preserve existing facts/snapshot semantics; supplemental text is evidence, not a claim of AST or dependency analysis. Consumers combine facts.files and externalEvidence into one source map. Capture is bounded; excluded/unreadable/outside files remain explicit unverifiable evidence, not guessed files.
