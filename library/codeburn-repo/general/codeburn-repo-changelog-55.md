---
title: "Changelog: Added (cont. 1)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-54.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-56.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (cont. 1).

## Added (cont. 1)

- optimize spots the same long block pasted at the start of many sessions. The new recurring-context detector groups sessions by their opening block - normalized for whitespace and ANSI, hashed over the first 2 KB - and reports a block of at least 1.5 KB that opens 5 or more sessions, with the top three by tokens, their session counts and the project each is confined to. It is a habit, not an apply-able fix: CodeBurn will not move your own text into CLAUDE.md for you, so the finding asks Claude to give the block a permanent home (a CLAUDE.md rule, or a file read on demand) and hand back a one-line pointer to open sessions with instead. Savings count the repeats only, never the first paste, and are marked estimated: provider usage is counted per API call, where the pasted block is mixed in with the system prompt, tool schemas and CLAUDE.md, so the block is sized from its own bytes. Injected system reminders and slash-command wrappers are not pastes and are skipped, and neither is a prompt a program wrote - an SDK session or a subagent task - read from the entry's flags, which survive the parser's large-line path. The opening block comes from the session scan that already runs, so nothing extra is read from disk.

## Added (cont. 2)

- Applied fixes get re-measured on every optimize run, and told plainly whether they worked. After codeburn optimize --apply, every still-applied fix comes back in an Applied fixes section on subsequent codeburn optimize runs, carrying the verdict act report already computes from the same reconciliation: worked (at least 70% of its window-scaled estimate realized), partial (something, but under that), no-effect (no measured reduction, printed with the exact codeburn act undo <id> that puts it back), or measuring for anything younger than the 3-day measurement window. The numbers are measured - provider-counted usage over the post-apply window - not re-estimated. --apply now says when the re-measure will happen, --format json gains appliedFixes[] (add-only), and the same section appears in the dashboard TUI and the desktop app. New codeburn optimize --auto-revert undoes the fixes that measured no reduction at all through the same code path as codeburn act undo; it never touches partial or still-measuring fixes, and never auto-reverts a CLAUDE.md rule (it prints the undo command instead), matching the --yes guardrail.
