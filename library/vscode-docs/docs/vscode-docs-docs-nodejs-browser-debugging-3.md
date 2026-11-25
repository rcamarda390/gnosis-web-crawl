---
title: "Browser debugging in VS Code: Focus emulation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/browser-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Browser debugging in VS Code: Focus emulation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging-2.md
---

# Browser debugging in VS Code

> Source: https://code.visualstudio.com/docs/nodejs/browser-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Browser debugging in VS Code: Focus emulation.

## Focus emulation

When you debug a web application and switch focus to VS Code, the browser page loses focus. This causes :focus CSS styles to disappear, document.hasFocus() to return false, and focus event handlers to stop firing as expected.

During a browser debug session, the Debug Options panel in the Run and Debug view provides an Emulate a focused page option. When you enable this option, the page behaves as if it still has focus, even when VS Code is in the foreground. The setting persists across debug sessions.

## Next steps

* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - Read about general VS Code debugging features.
* [Debugging Recipes](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-debugging-recipes.md) - Set up debugging for your favorite platform.
* [Validate a web app with browser tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-browser-agent-testing-guide.md): use an agent to check user interactions and verify fixes in the integrated browser, complementing breakpoint debugging.
