---
title: "optimize: After you apply"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/optimize.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use optimize: After you apply."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-optimize.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-optimize-3.md
---

# optimize

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/optimize.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use optimize: After you apply.

## After you apply

Applying a fix is a claim, so CodeBurn checks it. Every codeburn optimize run re-measures the
fixes still in place and prints them under Applied fixes, one line each:

| Line | Verdict | Meaning |
|---|---|---|
| ✓ unused-skills (7d ago): est. 300.0K -> measured 280.0K | worked | at least 70% of the estimate showed up in your sessions |
| ~ mcp-defer-threshold (5d ago): est. 600.0K -> measured 420.0K (-30% vs estimate) | partial | it helped, but under its estimate |
| ✗ bash-output-cap (6d ago): est. 41.0K -> measured 0 - did not help. Revert: codeburn act undo 3f2a1c04 | no-effect | no measured reduction at all |
| … mcp-remove (1d ago): measuring, check back after 3 days | measuring | too young, or the change has not taken effect in a session yet |

The estimate shown is the at-apply estimate scaled to the measured window, so the two numbers are
comparable. Both come from the same reconciliation codeburn act report prints — there is one set of
numbers, not two — and they are measured: provider-counted usage over the post-apply window.
Anything that cannot be measured (no baseline captured, a fix you reverted by hand, a
correlation-only kind like guard-install) stays on the measuring line with the reason, never a
claimed saving.

--format json carries the same list as appliedFixes[], and the section appears in the dashboard
TUI and the desktop app.

### --auto-revert

```bash
codeburn optimize --auto-revert
```

Off by default. It undoes exactly the fixes whose verdict is no-effect, through the same code path
as codeburn act undo (backups restored, drift check applied, the revert journaled). It never
touches a partial or still-measuring fix, and it never auto-reverts a claude-md-rule — those land
in whatever project directory you were in, the same reason --yes skips them, so it prints the undo
command and leaves the file alone.

## measured vs estimated

Each finding also carries a basis, printed next to its savings and summarised in the header as
N measured · M estimated:

- measured — the token number is summed from provider-counted usage on your own calls. Today
  that is context-heavy-sessions, cost-outliers and one-hour-cache-unused.
- estimated — the token number comes from a model: a per-tool schema size, a per-line CLAUDE.md
  cost, an average read size, a recovery fraction applied to real turn tokens. A detector that mixes
  counted tokens with a model counts as estimated.

Sessions whose cost the provider never reported (Kiro, Cursor, some Cline sessions price from
modelled token counts) are kept out of the cost-outliers peer comparison, so a modelled cost is
never called an outlier against provider-reported ones. When a provider only ever estimates, the
comparison falls back to those sessions and the finding reports itself as estimated.

In --format json, summary.measuredSavingsUSD is the share of summary.potentialSavingsCostUSD
that comes from measured findings.

## Reading the health grade

Health starts at 100 and loses points per finding: 15 for a high-impact one, 7 for medium, 3 for low.
The total penalty is capped at 80, so a long tail of small findings cannot sink the score to zero on
its own. The grade is a band over that score:

| Grade | Score |
|---|---|
| A | 90-100 |
| B | 75-89 |
| C | 55-74 |
| D | 30-54 |
| F | below 30 |

The grade rates your setup, not your spending: an expensive month with a clean configuration still
scores an A.

## Usage

```bash
codeburn optimize                       # scan the last 30 days
codeburn optimize -p today              # today only
codeburn optimize -p week               # last 7 days
codeburn optimize --provider claude     # restrict to one provider
codeburn optimize --format json         # setup health + findings as JSON
```
