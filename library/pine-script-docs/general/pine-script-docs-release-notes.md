---
title: "Release notes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-2.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes.

This page contains release notes describing notable changes to the Pine Script® experience.

## October 2026

#### Input alignment improvements

We’ve improved the horizontal alignment behavior of inline inputs in the “Settings/Inputs” tab. The new system allows coders to create big input groups with many inlined inputs that are still aligned with each other, without adding any manual aligning logic or spacing workarounds.

Previously, any input*() calls that used a non-empty inline argument had different alignment behavior from those that did not, affecting the readability and aesthetics of inputs in the tab. The typical workaround was to apply Unicode spaces to inline input titles to force horizontal alignment, but that workaround produced inconsistent results between different operating systems and devices.

Now, inline inputs follow different rules to align consistently with non-inline inputs, without requiring workarounds such as character padding in titles. However, these rules apply only if the inline inputs meet the following criteria:
- The first input*() call with specific inline and group arguments includes a non-empty title argument.
- All other inputs with the same inline and group arguments use an empty string ("") as the title argument.

Here’s an example of how this system changes properly formatted inputs to ensure all rows align:
