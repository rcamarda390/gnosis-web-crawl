---
title: "C7 external diagnostics: real-project validation: Persistent local tryout with real diagnostics"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 external diagnostics: real-project validation: Persistent local tryout with real diagnostics."
relates_to:
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-2.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-4.md
---

# C7 external diagnostics: real-project validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 external diagnostics: real-project validation: Persistent local tryout with real diagnostics.

## Persistent local tryout with real diagnostics

The local evidence workspace contains real-repos/tryout-ruff-0171/. It contains a fresh copy of all 1,600 tracked upstream files at 711af095, with unchanged file bytes, modes, configuration and symlinks. This is separate from the earlier freshness-probe copy, where a comment was intentionally appended. The original repository remains clean. That source copy, raw facts/reports, helper scripts and screenshots are local-only; they are not included in this change or made public by the paths below.

refresh-report.py explicitly ran the already cached Ruff 0.17.1 executable against this clean copy, without installing packages or modifying source. It produced 77 actual diagnostics over the same 191 selected files as the original 0.17.1 scope (175 Python and 16 TOML). source-identity.json, generation.json, the native report and its manifest retain that provenance. Running Archify does not rerun Ruff; refresh the native report and manifest explicitly with python3 "$c7_case/refresh-report.py" after changing the copied source.

Start the ordinary local entrypoint with:

```sh
c7_case="$C7_EVIDENCE_ROOT/real-repos/tryout-ruff-0171"
c7_checkout="$C7_CHECKOUT"
node "$c7_checkout/archify/bin/archify.mjs" start "$c7_case/source" \
  --ir "$c7_case/architecture.json" --map "$c7_case/overlay-map.json" \
  --language py --config "$c7_case/analysis.config.json" --out "$c7_case/view-live"
```

Set C7_EVIDENCE_ROOT to a local validation workspace and C7_CHECKOUT to this repository checkout. The command reuses a prepared case; cloning this repository alone does not supply the local evidence files. Reconstruct tool reports from the fixed upstream revisions/configurations above, recording generation-time hashes as described in [External diagnostics](https://github.com/tt-a1i/archify/blob/HEAD/archify/modules/code-analysis/docs/EXTERNAL-DIAGNOSTICS.md#bind-a-report-to-its-actual-source). The placeholders do not imply that another machine has the original author's directories or cached executables.

## Persistent local tryout with real diagnostics (cont. 1)

Open the printed localhost URL and click Code Analysis. The IR is a directory grouping of the actual source: five directories containing the reported diagnostics and 22 other selected directory groups. It draws no inferred runtime dependency arrows. The explicit map covers all 27 modules; modules.excludeRoles: [] includes the tests that Ruff actually scanned, so their 19 diagnostics are also mapped. The native report and its original levels are unchanged; mapped severity depends on the case configuration. Set explicit external.severity: "source" when reproducing the historical 77-error presentation; omitting it now selects warning. Internal finding rules are disabled only in the Archify case configuration to keep this import-focused tryout separate from structural findings.

serve-validation.json records the initial public-entrypoint HTTP/data checks, and task.json / task.md hold a source-verified real ISC004 task. Later frontend checks used view-live/analysis/; the earlier view/analysis/ still contains an older script snapshot and must not be presented as current UI evidence. A fresh invocation of the command above builds the current source into its chosen output. The localhost port is allocated at each start; the directory and command are reusable after stopping the current server.

The earlier ui-v2/architecture.json describes Archify's C7 processing flow for an interaction prototype. Its component names and sample workflow are demonstration content. The tryout-ruff-0171 directory map, source report and task use actual Trail of Bits source and Ruff results. The 77 remain the explicitly labeled newer-version compatibility results, while the separate canonical root-CI Ruff 0.14.13 scan remains clean.
