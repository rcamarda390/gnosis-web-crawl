---
title: "Working with JavaScript: Which features are impacted?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/working-with-javascript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Working with JavaScript: Which features are impacted?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript-5.md
---

# Working with JavaScript

> Source: https://code.visualstudio.com/docs/nodejs/working-with-javascript.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Working with JavaScript: Which features are impacted?.

## Which features are impacted?

Here's an incomplete list of features that are either disabled or have more limited functionality in partial mode:

- All opened files are treated as part of a single project.
- Configuration options from your jsconfig or tsconfig (such as target) are not respected.
- Only syntax errors are reported. Semantic errors — such as accessing an unknown property or passing the wrong type to a function — are not reported.
- Quick Fixes for semantic errors are disabled.
- Symbols can only be resolved within the current file. Any symbols imported from other files will be treated as being of the any type.
- Commands such as Go to Definition and Find All References will only work for opened files instead of across the entire project. This also means that symbol from any packages you install under node_module will not be resolved.
- Workspace symbol search will only include symbols from currently opened files.
- Auto imports are disabled.
- Renaming is disabled.
- Many refactorings are disabled.

Some additional features are disabled on vscode.dev and github.dev:

- [Automatic type acquisition](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript.md) is currently not supported.

## Checking if you are in partial mode

To check if the current file is using partial mode IntelliSense instead of project-wide IntelliSense, hover over the JavaScript or TypeScript language status item in the status bar:

Partial mode status item

The status item will show Partial mode if the current file is in partial mode.
