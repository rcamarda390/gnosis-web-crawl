---
title: "Publishing scripts: Visibility types"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/publishing
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Publishing scripts: Visibility types."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-4.md
---

# Publishing scripts

> Source: https://www.tradingview.com/pine-script-docs/writing/publishing · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Publishing scripts: Visibility types.

## Visibility types

A script publication’s visibility type determines whether other users can see the source code, and whether anyone or only authorized individuals can use the script. The possible types are [open-source](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), [protected](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), and [invite-only](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md). The “Visibility” options on the second page of the “Publish script” window specify a script’s visibility type:

NoticeAs with the [privacy type](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), you cannot change a script’s visibility type after you publish it. Make sure you select the appropriate option while [preparing](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) your publication.

## Open

A script published with the “Open” setting is open-source, meaning anyone who views the publication or uses the script can access its Pine Script code. Most script publications on TradingView use this setting because it allows programmers to demonstrate their Pine knowledge and provide code for others to verify, learn from, modify, and build upon.

An open-source script’s page displays the source code in an expandable window above the comments. The window also includes the option to view the source code directly inside the Pine Editor in a separate tab:

When a user adds the script to their chart, they can also view the source code in the Pine Editor at any time by selecting the “Source code” option in the script’s status line:

Note that:
- When a published script’s code is open inside the Pine Editor, it is read-only. Users cannot edit the code without creating a working copy, and any changes to that copied code do not affect the original published script.
- All open-source scripts on TradingView use the [Mozilla Public License 2.0](https://www.mozilla.org/en-US/MPL/2.0/) by default. Authors wanting to use alternative licenses can specify them in the source code.
- All script publications that reuse code from another open-source script must meet the “Open-source reuse” criteria outlined in our [Script Publishing Rules](https://www.tradingview.com/support/solutions/43000590599-script-publishing-rules/). These rules take precedence over any provisions from an open-source license.

## Open (cont. 1)

TipOpen-source scripts are eligible for inclusion in our [Editors’ picks](https://www.tradingview.com/scripts/editors-picks/) section, which showcases exceptional publications from our growing community of script authors. The Editors’ picks are selected from [public](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), open-source scripts that are original, provide potential value to users, include a helpful description, and comply with our [House Rules](https://www.tradingview.com/house-rules/).

## Protected

A script published with the “Protected” setting has closed-source code, meaning the code is protected and not viewable to any user except the author. Although users cannot access the source code, they can add the script to their charts and use it freely. This visibility option is available only to script authors with paid [plans](https://www.tradingview.com/pricing/).

Closed-source script publications are ideal for authors wanting to share their unique Pine Script creations with the community without exposing their distinct calculations and logic. They are not for sharing closed-source scripts that reproduce the behaviors of [open-source](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) ones. As such, when an author publishes a closed-source script, the publication’s description should include information that helps users understand the script’s unique characteristics that require protecting the code. See our [Script Publishing Rules](https://www.tradingview.com/support/solutions/43000590599-script-publishing-rules/) to learn more.
