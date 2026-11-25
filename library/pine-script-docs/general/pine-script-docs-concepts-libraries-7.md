---
title: "Libraries: Publishing a library"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/libraries
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Libraries: Publishing a library."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries-8.md
---

# Libraries

> Source: https://www.tradingview.com/pine-script-docs/concepts/libraries · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Libraries: Publishing a library.

## Publishing a library

Before you or other Pine Script programmers can reuse any library, it must be published. If you want to share your library with all TradingViewers, publish it publicly. To use it privately, use a private publication. As with indicators or strategies, the active chart when you publish a library will appear in both its widget (the small placeholder denoting libraries in the TradingView scripts stream) and script page (the page users see when they click on the widget).

Private libraries can be used in public Protected or Invite-only scripts.

After adding our example library to the chart and setting up a clean chart showing our library plots the way we want them, we use the Pine Editor's “Publish Script” button. The “Publish Library” window comes up:

Note that:
- We leave the library's title as is (the title argument in our [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) declaration statement is used as the default). While you can change the publication's title, it is preferable to keep its default value because the title argument is used to reference imported libraries in the [import](https://www.tradingview.com/pine-script-reference/v6/#kw_import) statement. It makes life easier for library users when your publication's title matches the actual name of the library.
- A default description is built from the [compiler annotations](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) we used in our library. We will publish the library wihout retouching it.
- We chose to publish our library publicly, so it will be visible to all TradingViewers.
- We do not have the possibility of selecting a visibility type other than “Open” because libraries are always open-source.
- The list of categories for libraries is different than for indicators and strategies. We have selected the “Statistics and Metrics” category.
- We have added some custom tags: “all-time”, “high” and “low”.

## Publishing a library (cont. 1)

The intended users of public libraries being other Pine programmers; the better you explain and document your library's functions, the more chances others will use them. Providing examples demonstrating how to use your library's functions in your publication's code will also help.

## House Rules

Pine libraries are considered “public domain” code in our [House Rules on Script Publishing](https://www.tradingview.com/support/solutions/43000590599), which entails that permission is not required from their author if you call their functions or reuse their code in your open-source scripts. However, if you intend to reuse code from a Pine Script library's functions in a public protected or invite-only publication, explicit permission for reuse in that form is required from its author.

Whether using a library's functions or reusing its code, you must credit the author in your publication's description. It is also good form to credit in open-source comments.
