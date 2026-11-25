---
title: "Publishing scripts: Publication settings (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/publishing
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Publishing scripts: Publication settings (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-11.md
---

# Publishing scripts

> Source: https://www.tradingview.com/pine-script-docs/writing/publishing · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Publishing scripts: Publication settings (cont. 1).

## Publication settings (cont. 1)

The publication can also include custom, non-preset search tags for additional discoverability. To add custom tags to the publication, select the “Show more” option, then enter a list of searchable keywords in the “Tags” field:

## Publishing and editing

After following all necessary steps to [prepare](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) a script publication, including fine-tuning the source code, cleaning the chart, and adding a helpful [title and description](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), select the “Publish…” button at the bottom of the last page of the “Publish script” window to publish the script.

If the publication’s [privacy type](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) is set to [public](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), there is a checkbox above the “Publish…” button, which the author must select before they can create the publication. This checkbox confirms awareness of the [House Rules](https://www.tradingview.com/house-rules/) and the consequence of the script becoming hidden from the community if it does not follow them:

When the script is published, the “Publish script” window closes automatically, and TradingView opens the new publication’s script page. The page includes “Edit” and “Delete” buttons in the top-right corner. If the script is public, these buttons are available for only 15 minutes. If private, they are always available.

Selecting the “Edit” button opens the “Edit script” window, where the author can change the title, description, and search tags:

Note that:
- The “Privacy settings” and “Visibility” fields on the second page of this window are not editable.
- The “Edit script” window does not provide options to edit the published source code, chart, or strategy report. To change these details, publish a [script update](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md).

## Script updates

Authors can update their [public](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) or [private](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) scripts over time to add new features, fix bugs, optimize performance, etc. To publish an update to an existing script, confirm that the new source code differs from the code in the last published version. Then, add the updated script to the chart and select the “Publish…” option in the top-right of the Pine Editor to open the “Publish script” window.

After opening the window, select the “Update existing script” option at the top of the first page:

In this publishing mode, the first text field specifies the existing script to update, not the title of a new publication. Enter the existing publication’s title in the field or select the title from the available options in the dropdown menu:

Below the title field is a checkbox specifying whether the update will affect the publication’s chart. If unchecked (default), the script page will copy the author’s current chart to showcase the changes. If checked, the publication will continue using its existing chart display:

NoticeIf you plan to update the publication’s chart, [prepare the chart](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) before opening the “Publish script” window, just as you would with a new publication.

The text field below the checkbox is where the author explains the changes made to the script. The publication will display the parsed text from this field beneath the description as dated release notes on the script page. The contents of this field do not modify the publication’s original description and are displayed in addition to it:
