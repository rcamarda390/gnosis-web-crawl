---
title: "Publishing scripts: Invite-only"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/publishing
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Publishing scripts: Invite-only."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-5.md
---

# Publishing scripts

> Source: https://www.tradingview.com/pine-script-docs/writing/publishing · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Publishing scripts: Invite-only.

## Invite-only

A script published with the “Invite-only” setting has closed-source code. No user except the author can view the code. Additionally, unlike a [protected](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) script, only users invited by the author can add the script to their charts and use it. This visibility option is available only to script authors with Premium and higher-tier [plans](https://www.tradingview.com/pricing/).

Below the description on the invite-only script page, the author can see a “Manage access” button. This button opens a dialog box where the author specifies which users have access to the script:

Script authors typically use invite-only publications to provide interested users with unique scripts, often in exchange for payment. As such, invite-only script authors are considered vendors. In addition to the [House Rules](https://www.tradingview.com/house-rules/) and [Script Publishing Rules](https://www.tradingview.com/support/solutions/43000590599-script-publishing-rules/), which apply to all script authors, vendors must understand and follow our [Vendor Requirements](https://www.tradingview.com/support/solutions/43000549951-vendor-requirements/).

Notice

[Public](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) invite-only scripts are the only published scripts for which authors can require payment to access. Selling access to [private](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) scripts is prohibited, and authors cannot charge users for access to [open-source](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) or [protected](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) scripts because they are, by definition, free to use.

TradingView does not benefit from script sales. Transactions concerning invite-only scripts are strictly between users and vendors; they do not involve TradingView.

## Preparing a publication

At the start of the script publishing process, authors verify and refine their [source code](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) to ensure correct functionality. Then, they prepare their [chart visuals](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) and, for strategies, the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), to showcase their script’s behaviors. After finalizing these details, authors select the “Publish…” button to open the “Publish script” window, where they set the [title](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), write a helpful [description](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), and then define the publication’s [settings](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md).

The sections below provide a step-by-step overview of this preparation process and list practical recommendations for creating helpful, user-friendly publications based on our [Script Publishing Rules](https://www.tradingview.com/support/solutions/43000590599-script-publishing-rules/) and best practices.

## Source code

When an author publishes a script, the publication creates an independent copy of the source code, which becomes part of the publication’s version history. If the published code contains incorrect or misleading calculations, produces unexpected behaviors, or uses excessive runtime resources, those issues are only fixable through [script updates](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md).

Therefore, regardless of a publication’s intended [visibility type](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), we recommend validating the source code before publishing it to confirm that the script is readable, usable, programmed correctly, and compliant.
