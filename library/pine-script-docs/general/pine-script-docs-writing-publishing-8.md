---
title: "Publishing scripts: Title and description (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/publishing
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Publishing scripts: Title and description (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-9.md
---

# Publishing scripts

> Source: https://www.tradingview.com/pine-script-docs/writing/publishing · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Publishing scripts: Title and description (cont. 1).

## Title and description (cont. 1)

When defining the title of a script publication:
- Use text that hints at the script’s purpose or functionality. A meaningful title helps users understand and search for the publication.
- Use English text only. If the script is [public](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), it is available to the global TradingView community. To help ensure the script is understandable, English is required by our [Script Publishing Rules](https://www.tradingview.com/support/solutions/43000590599-script-publishing-rules/) because it is the most common language used for international communication.
- Include only standard 7-bit ASCII characters to ensure readability and searchability. Do not include emoji or other special characters in this text.
- Avoid using all capital letters in the text, except for abbreviations such as “RSI”, “EMA”, etc. Text with whole words written in ALL CAPS is distracting for users.
- Do not include misleading or unsubstantiated statements about the script (e.g., “90% win rate”).
- Do not include website references, social media handles, or other forms of advertisement.

The second text field determines the publication’s description. The toolbar at the top contains several options that insert markup tags into the field for adding text formats, Pine code blocks, lists, and more. The script page displays the complete, parsed text from this field below the published chart or strategy report:

## Title and description (cont. 2)

Most of the markup for publication descriptions requires surrounding raw text with an opening tag (e.g., [b]) and a matching closing tag with a forward slash (e.g., [/b]). Some tags also require additional syntax. Here, we list the available tags and explain how they work:
- The [b][/b], [i][/i], and [s][/s] tag pairs respectively apply bold, italic, and strikethrough formatting to the enclosed text.
- The [pine][/pine] tags format the enclosed multi-line text as a Pine code block with syntax highlighting on a new line.
- The [list][/list] tags create a bulleted list. Each line between these tags that starts with the special [*] tag defines a separate bullet. To create a numbered list, use [list=1] as the opening tag.
- The [quote][/quote] tags format the enclosed multi-line text as a block quotation.
- The [url=][/url] tags create a hyperlink to a specified URL. For example, [url=https://www.tradingview.com/]myLink[/url] formats the text “myLink” as a link to TradingView’s home page. Use these tags to create links to relevant TradingView pages and standard reference materials. Avoid linking to social media or other websites, as our [House Rules](https://www.tradingview.com/house-rules/) forbid advertising in publications.
- The [image][/image] tags render a chart image from an enclosed URL for either a [snapshot](https://www.tradingview.com/support/solutions/43000482537-how-do-i-take-a-snapshot-and-share-it-afterwards/) or an idea publication. These tags are optional, as publications can render images from snapshot and idea URLs automatically. Before taking a snapshot, [prepare the chart](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) for readability, as you would for a publication’s chart.
- The $ character adds a hyperlink to a specific symbol’s overview page when it precedes a valid symbol or ticker identifier. For example, $AMEX:SPY creates a link to the [SPY symbol overview](https://www.tradingview.com/symbols/AMEX-SPY/).
