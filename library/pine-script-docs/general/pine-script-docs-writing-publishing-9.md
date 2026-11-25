---
title: "Publishing scripts: Title and description (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/publishing
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Publishing scripts: Title and description (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-10.md
---

# Publishing scripts

> Source: https://www.tradingview.com/pine-script-docs/writing/publishing · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Publishing scripts: Title and description (cont. 3).

## Title and description (cont. 3)

Writing a helpful description is a critical step in the script publishing process, as users rely on the provided information to understand a published script. Below, we list a few helpful recommendations for preparing descriptions based on some of the key criteria outlined in our [Script Publishing Rules](https://www.tradingview.com/support/solutions/43000590599-script-publishing-rules/):
- Include relevant, self-contained details that help users understand the script’s purpose, how it works, how to use it, and why it is original, regardless of the intended [visibility type](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md). Even if the publication is [open-source](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), the description should cover this information because not all users understand a script by reading its Pine Script code. Furthermore, an informative description helps users verify that the script works as intended.
- If the publication is closed-source ([protected](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) or [invite-only](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md)), include accurate details about the script’s unique qualities that require hiding the source code. Closed-source scripts that match the behaviors of open-source scripts do not benefit our community.
- Do not make unsubstantiated statements about the script’s capabilities or performance. If the text contains claims about the script, it should include details substantiating them to avoid misleading traders.
- If the text contains emoji or other non-ASCII characters, ensure it uses them sparingly to maintain readability. Likewise, avoid using all capital letters throughout the text because it reduces readability.

## Title and description (cont. 4)

- The description can include languages other than English. However, the text should begin with an English explanation to help users in different regions understand the publication. Additionally, if the source code does not use English for input titles or other user interface text, the description should contain English translations of those elements.

## Publication settings

The second page of the “Publish script” window is where authors specify a script publication’s settings and search tags. This page is accessible only after adding a [title and description](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) for the script on the previous page and selecting the “Continue” button:

The two fields at the top of the page specify the script’s [privacy](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) and [visibility](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) types. Ensure both fields use the correct options, as these settings cannot change after the script is published.

TipEven if you intend to share your script publicly, we recommend publishing a [private](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) version first. You can use the private publication as a draft of the release to ensure the content is correct, then create a new [public](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) version with the verified description. See the section on [private drafts](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) below to learn more.

Note that setting the publication’s visibility type to [invite-only](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) reveals an additional “Author’s instructions” field, which cannot remain empty. This field is where vendors provide necessary information for users to request access to their script, such as direct contact details and links to instructional pages. The contents of this field will appear below the description on the invite-only script page:

The remaining input fields on this page provide options to assign tags (keywords) to the publication for discoverability. The “Category” field contains a menu where the author can select up to three preset category tags for the publication. If the script is [public](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), users can search the specified categories to discover it:
