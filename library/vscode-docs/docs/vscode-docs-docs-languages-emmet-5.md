---
title: "Emmet in Visual Studio Code: Abbreviations are failing to expand"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/emmet.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Emmet in Visual Studio Code: Abbreviations are failing to expand."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet-4.md
---

# Emmet in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/emmet.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Emmet in Visual Studio Code: Abbreviations are failing to expand.

## Abbreviations are failing to expand

First, check if you're using custom snippets (if there is a snippets.json file being picked up by the setting(emmet.extensionsPath) setting). The format of custom snippets changed in VS Code release 1.53. Instead of using | to indicate where the cursor position is, use tokens such as ${1}, ${2}, etc. instead. The [default CSS snippets file](https://github.com/emmetio/emmet/blob/master/src/snippets/css.json) from the emmetio/emmet repository shows examples of the new cursor position format.

If abbreviations are still failing to expand:

* Check the [builtin extensions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) to see if Emmet has been disabled.
* Try restarting the extension host by running the Developer: Restart Extension Host (workbench.action.restartExtensionHost) command in the [Command Palette](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md).

## Where can I set all the preferences as documented in [Emmet preferences](https://docs.emmet.io/customization/preferences/)?

You can set the preferences using the setting setting(emmet.preferences). Only a subset of the preferences that are documented in [Emmet preferences](https://docs.emmet.io/customization/preferences/) can be customized. Please read the preferences section under [Emmet configuration](by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet.md).

## Any tips and tricks?

Of course!

* In CSS abbreviations, when you use :, the left part is used to fuzzy match with the CSS property name and the right part is used to match with CSS property value. Take full advantage of this by using abbreviations like pos:f, trf:rx, fw:b, etc.
* Explore all other Emmet features as documented in [Emmet Actions](https://docs.emmet.io/actions/).
* Don't hesitate to create your own [custom Emmet snippets](by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet.md).
