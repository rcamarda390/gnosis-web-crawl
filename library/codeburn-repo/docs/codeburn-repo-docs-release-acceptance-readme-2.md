---
title: "CodeBurn release acceptance: Privacy and safety"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/release-acceptance/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn release acceptance: Privacy and safety."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-release-acceptance-readme.md
---

# CodeBurn release acceptance

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/release-acceptance/README.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn release acceptance: Privacy and safety.

## Privacy and safety

- Telemetry and remote sync stay off unless a named test explicitly authorizes a local receiver or dry run.
- Never print secrets or enumerate environment variables. Preserve Keychain entries.
- Provider histories and real caches are read-only; destructive recovery uses copies.
- Screenshots and logs must be reviewed for project names, paths, spend, account data, and credentials before sharing.
- Release signing/notarization, unexpected permissions, credentials, CAPTCHAs, and irreversible deletion are human gates.

## Files

- cases.csv: stable test IDs, method, evidence, threshold, automation, and release-blocking policy.
- AGENT-RUNBOOK.md: copyable execution contract for an audit agent.
- ledger.schema.json: required run-record structure.
- ledger/history.jsonl: append-only record of what worked at each exact artifact.
- templates/: timing, click-through, accuracy, finding, and residue headers.
- scripts/release-acceptance/run.mjs: provenance, automated tests, package identity, checksums, logs, and dirty-worktree detection.

Wait-path performance numbers for session parse, incremental re-parse, period switch, and CLI cold start live in [scripts/perf/](https://github.com/getagentseal/codeburn/blob/HEAD/scripts/perf/) and [perf/README.md](https://github.com/getagentseal/codeburn/blob/HEAD/perf/README.md). That harness emits the timings.csv template; it does not replace this runner or claim installed Desktop/Menu Bar UI.

## Ownership

Agents can autonomously run deterministic tests, package locally, calculate fixture truth, profile, collect screenshots, test recovery on copies, and draft findings. Humans own product semantics, SLA choices, Apple credentials/signing, unexpected security prompts, real-account consent, and affected-machine validation. No agent should merge, publish a release, or transmit data merely because the automated ledger is green.
