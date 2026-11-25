---
title: "Docs index: docs/release-acceptance/"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Docs index: docs/release-acceptance/."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-readme.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-readme-2.md
---

# Docs index

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/README.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Docs index: docs/release-acceptance/.

## docs/release-acceptance/

- [release-acceptance/README.md](by-subject/codeburn-repo/docs/codeburn-repo-docs-release-acceptance-readme.md) — This directory turns the August 2026 dogfood audit into a repeatable release gate.
- [release-acceptance/AGENT-RUNBOOK.md](by-subject/codeburn-repo/docs/codeburn-repo-docs-release-acceptance-agent-runbook.md) — Use this contract when assigning a CodeBurn candidate to an audit agent.
- [release-acceptance/cases.csv](https://github.com/getagentseal/codeburn/blob/HEAD/docs/release-acceptance/cases.csv) — CSV, columns: id, phase, persona, surface, test, method, automation, evidence, threshold, blocking, owner.
- [release-acceptance/ledger.schema.json](https://github.com/getagentseal/codeburn/blob/HEAD/docs/release-acceptance/ledger.schema.json) — JSON Schema titled "CodeBurn release acceptance run".
- [release-acceptance/ledger/history.jsonl](https://github.com/getagentseal/codeburn/blob/HEAD/docs/release-acceptance/ledger/history.jsonl) — JSON Lines log; each line is one release-acceptance run record (run_id, verdict, surfaces, findings, evidence).
- [release-acceptance/templates/accuracy.csv](https://github.com/getagentseal/codeburn/blob/HEAD/docs/release-acceptance/templates/accuracy.csv) — CSV template, columns: run_id, case_id, persona, surface, filter, provider, session_id, expected/actual token and cost fields, status, evidence, notes.
- [release-acceptance/templates/click-through.csv](https://github.com/getagentseal/codeburn/blob/HEAD/docs/release-acceptance/templates/click-through.csv) — CSV template, columns: run_id, case_id, persona, surface, destination_or_control, prerequisites, action, resulting_state, status, feedback_ms, settled_ms, screenshot, accessibility_notes, notes.
- [release-acceptance/templates/findings.csv](https://github.com/getagentseal/codeburn/blob/HEAD/docs/release-acceptance/templates/findings.csv) — CSV template, columns: run_id, id, severity, status, confidence, frequency, persona, surface, candidate_sha, version, prerequisites, repro, expected, actual, evidence, privacy_impact, owner, size, execution_lane, acceptance_condition.
- [release-acceptance/templates/residue.csv](https://github.com/getagentseal/codeburn/blob/HEAD/docs/release-acceptance/templates/residue.csv) — CSV template, columns: run_id, kind, path, active, version, bundle_id, sha256, size_bytes, process_pid, package_manager, disposition, backup_path, notes.

## docs/release-acceptance/ (cont. 1)

- [release-acceptance/templates/timings.csv](https://github.com/getagentseal/codeburn/blob/HEAD/docs/release-acceptance/templates/timings.csv) — CSV template, columns: run_id, case_id, surface, persona, operation, trial, cache_state, start_monotonic_ms, first_feedback_ms, first_useful_ms, complete_ms, cpu_peak_pct, rss_peak_bytes, calls, tokens, cost_usd, identical_totals, notes.

## docs/sync/

- [sync/README.md](by-subject/codeburn-repo/docs/codeburn-repo-docs-sync-readme.md) — Push your AI usage telemetry to a shared backend so teams can track adoption, budgets, and ROI across developers.
- [sync/DEVELOPER.md](by-subject/codeburn-repo/docs/codeburn-repo-docs-sync-developer.md) — Architecture, protocol, server contract, and testing for codeburn sync.
