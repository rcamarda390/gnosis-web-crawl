---
title: "Techniques: How can I organize my script’s inputs in the Settings/Inputs tab?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: How can I organize my script’s inputs in the Settings/Inputs tab?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-17.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: How can I organize my script’s inputs in the Settings/Inputs tab?.

## How can I organize my script’s inputs in the Settings/Inputs tab?

A script’s plots and inputs constitute its user interface. The following example script uses the following techniques to organize inputs for greater clarity:
- Grouping inputs: Create a section header for a group of inputs by using the group parameter in the [input()](https://www.tradingview.com/pine-script-reference/v6/#fun_input) functions. Use constants for group names to simplify any potential name changes.
- Visual boundaries: Use ASCII characters to create separators, establishing visual boundaries for distinct group sections. For continuous separator lines, reference group headers 1 and 2 in our script below, which use ASCII characters 205 or 196. Conversely, the dash (ASCII 45) and Em dash (ASCII 151), shown in group headers 3 and 4, do not join continuously, resulting in a less visually appealing distinction. Note that Unicode characters might display differently across different machines and browsers, potentially altering their appearance or spacing for various users.
- Indentation of sub-sections: For a hierarchical representation, use Unicode whitespace characters to indent input sub-sections. Group 3 in our script uses the Em space ( ) 8195 (0x2003) to give a tab-like spacing.
- Vertical alignment of inlined inputs: In our script, Group 1 shows how vertical alignment is difficult when inline inputs have varied title lengths. To counteract this misalignment, Group 2 uses the Unicode EN space ( ): 8194 (0x2002) for padding, since regular spaces are stripped from the label. For precise alignment, use different quantities and types of Unicode spaces. See [here](https://jkorpela.fi/chars/spaces.html) for a list of Unicode spaces of different widths. Note that, much like the separator characters, the rendering of these spaces might differ across browsers and machines.

## How can I organize my script’s inputs in the Settings/Inputs tab? (cont. 1)

- Placing inputs on one line: Add multiple related inputs into a single line using the inline parameter. Group 4 in our script adds the title argument to just the first input and skips it for the others.
