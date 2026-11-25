---
title: "Code Navigation: Reference information"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/editingevolved.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Code Navigation: Reference information."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved-4.md
---

# Code Navigation

> Source: https://code.visualstudio.com/docs/editing/editingevolved.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Code Navigation: Reference information.

## Reference information

Some languages like C# support inline reference information, that is updated live. This allows you to quickly analyze the impact of your edit or the popularity of your specific method or property throughout your project:

Reference information

> Tip: Directly invoke the Peek References action by clicking on these annotations.

> Tip: Reference information shown in CodeLens can be turned on or off through the setting(editor.codeLens) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

## Rename symbol

Some languages support rename symbol across files. Press kb(editor.action.rename) and then type the new desired name and press kbstyle(Enter). All usages of the symbol will be renamed, across files.

Rename

## Errors & warnings

Warnings or Errors can be generated either via [configured tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md), by rich language services, or by linters, that constantly analyze your code in the background. Since we love bug-free code, warnings and errors show up in multiple places:

* In the Status Bar, there is a summary of all errors and warnings counts.
* You can click on the summary or press kb(workbench.actions.view.problems) to display the PROBLEMS panel with a list of all current errors.
* If you open a file that has errors or warnings, they will be rendered inline with the text and in the overview ruler.

errors in problems panel

> Tip: To loop through errors or warnings in the current file, you can press kb(editor.action.marker.next) or kb(editor.action.marker.prev) which will show an inline zone detailing the problem and possible Code Actions (if available):

Errors and Warnings Inline

## Code Action

Warnings and Errors can provide Code Actions (also known as Quick Fixes) to help fix issues. These will be displayed in the editor in the left margin as a lightbulb. Clicking on the lightbulb will either display the Code Action options or perform the action.

## Inlay Hints

Some languages provide inlay hints: that is additional information about source code that is rendered inline. This is usually used to show inferred types. The sample below shows inlay hints that display the inferred types of JavaScript variables and function return types.

Inlay hints for inferred types in TypeScript

Inlay hints can be enabled/disabled with the setting(editor.inlayHints.enabled) setting, the default is enabled. Extensions, like TypeScript or Rust, are needed to provide the actual inlay hint information.

## Outgoing link protection

For your protection, VS Code displays a prompt before opening an outgoing website link from the editor.

Outgoing link prompt

You can proceed to the external website in your browser or have the options to copy the link or cancel the request. If you choose Configure Trusted Domains, a dropdown lets you trust the exact URL, trust the URL domain and subdomains, or trust all domains to disable outgoing link protection.

Configure Trusted Domains dropdown

The option to Manage Trusted Domains, also available at any time from the Command Palette, brings up the Trusted Domains JSON file, where you can add, remove, or modify trusted domains.

```jsonc
// You can use the "Manage Trusted Domains" command to open this file.
// Save this file to apply the trusted domains rules.
[
  "*.twitter.com"
]
```

The Trusted Domains JSON file also has comments with examples of the supported domain formats and a list of the domains trusted by default, such as https://*.visualstudio.com and https://*.microsoft.com.

## Next steps

Now that you know how the editor works, time to try a few other things...

* [Intro Video - Code Editing](https://code.visualstudio.com/docs/introvideos/codeediting.md) - Watch an introductory video on code editing features.
* [User Interface](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) - In case you missed a basic orientation around VS Code.
* [Key Bindings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) - Learn how to modify keyboard shortcuts to your preference.
* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - This is where VS Code really shines.
