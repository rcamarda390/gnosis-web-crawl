---
title: "Publishing scripts: Script updates (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/publishing
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Publishing scripts: Script updates (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-12.md
---

# Publishing scripts

> Source: https://www.tradingview.com/pine-script-docs/writing/publishing · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Publishing scripts: Script updates (cont. 1).

## Script updates (cont. 1)

When publishing release notes, prepare them similarly to the [description](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md). Provide self-contained information allowing users to understand the changes included in the update, how they impact the script’s functionality, and what benefits the changes provide over the previous version.

NoticeAfter you publish a script update, the release notes are finalized immediately and cannot be changed. Therefore, we recommend using [private drafts](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) to validate script updates before committing to [public](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) releases.

The bottom of the page contains an expandable difference checker, which displays a side-by-side or inline comparison between the new source code and the last published version. We recommend inspecting and confirming the code differences before publishing an update, because all updates are preserved in the script’s version history:

After confirming the details on the first page of the “Publish script” window, select “Continue” to move to the final page, then select the “Publish new version” button at the bottom to finalize the script update.

Note that:
- The “Privacy settings” and “Visibility” fields appear grayed out on the last page of the window for script updates because authors cannot change these settings for existing script publications.

## Tips

Use the following tips and our recommendations in the [Preparing a publication](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) section above to create helpful, compliant script publications.

## Private drafts

New script authors occasionally overlook the importance of reviewing their content before sharing it publicly, leading to unintentional errors in their published script descriptions, such as typos, incorrect statements, or House Rule violations.

The title and description of a [public](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) script are editable for only 15 minutes. After that time, the content becomes final. If the published text contains mistakes, the author cannot [edit](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) or [update](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) the publication to fix them.

In contrast, [private](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) scripts are always editable, making them valuable tools for drafting public script releases. Private drafts help authors avoid uncaught mistakes in their public versions and ensure quality for script users. Therefore, we strongly recommend starting every script publication with a private draft.

## Private drafts (cont. 1)

When using private publications as drafts for public releases, follow this simple process:
1. [Prepare](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) the draft publication’s content as you would for a public script, but set the “Privacy settings” field to “Private” on the last page of the “Publish script” window.
1. Check the private draft’s script widget and script page to verify whether the publication’s content appears as intended. If there are mistakes in the draft’s source code, chart, or strategy report, fix them by publishing an [update](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md). To fix errors in the draft’s title or description, select the “Edit” option on the script page and add the corrected text to the appropriate field.
1. After validating the draft, open the “Edit script” window and copy the raw text from the description field.
1. Prepare a new, public script publication using the updated source code and verified description text.
1. After publishing the public version, you can delete the private draft using the “Delete” option at the top-right of its script page.
