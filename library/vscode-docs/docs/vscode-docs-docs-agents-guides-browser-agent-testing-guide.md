---
title: "Build and validate a web app with browser tools"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/browser-agent-testing-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Build and validate a web app with browser tools."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-browser-agent-testing-guide-2.md
---

# Build and validate a web app with browser tools

> Source: https://code.visualstudio.com/docs/agents/guides/browser-agent-testing-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Build and validate a web app with browser tools.

Browser tools let an agent check a running web app instead of relying only on its source code. The agent can open the app, interact with it, inspect the result, and repeat a failing interaction after a fix.

In this guide, you build a calculator, validate it against explicit acceptance criteria, and practice reproducing and fixing a defect. Use the Copilot harness in the Chat view. The generated implementation can vary but the expected behavior stays the same.

These interactive checks provide feedback during development. They don't automatically create a saved test suite or prove that the entire app is correct.

## Prerequisites

* [Install Visual Studio Code](https://code.visualstudio.com/download).
* [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md).
* Leave setting(workbench.browser.enableChatTools) turned on, which is the default.

The sample uses HTML, CSS, and JavaScript without a build step or additional dependencies.

## Define the acceptance criteria

Decide what the agent should observe before asking it to validate the app. For this calculator, use the following checks:

| Check | Actions | Expected result |
|-------|---------|-----------------|
| Digit buttons | Clear the calculator, then select a digit. Repeat for each digit from 0 to 9. | The display shows the selected digit. |
| Addition | Enter 3 + 5 =. | 8 |
| Subtraction | Enter 9 - 4 =. | 5 |
| Multiplication | Enter 6 * 7 =. | 42 |
| Division | Enter 8 / 2 =. | 4 |
| Clear | Enter 9 +, select Clear, then enter 2 + 3 =. | Clear displays 0 and resets the pending operation. The new calculation returns 5. |
| Division by zero | Enter 7 / 0 =. | Error, not Infinity or NaN. |

Start each independent check with Clear so that a previous calculation doesn't affect the result.

## Step 1: Check browser tool availability

1. Create a project folder and open it in VS Code.
1. Open the Chat view (kb(workbench.action.chat.open)), start a new chat, and select Copilot as the Session Target and Agent from the agent picker.
1. Select Open Customizations in the Chat view title bar > Tools and verify that Integrated Browser is selected.

If the tools are missing, check setting(workbench.browser.enableChatTools). Organization policy can also turn them off. See [browser tools troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md).

## Step 2: Build the calculator

Ask the agent to build the app with the behavior you intend to verify:

```prompt
Create a calculator using index.html, styles.css, and script.js.
Use plain HTML, CSS, and JavaScript without dependencies or a build step.
It must work when index.html is opened directly in a browser.

Include buttons for digits 0-9, addition, subtraction, multiplication,
division, Clear, and equals. Show the entered value and calculation result.
Clear must reset the display to 0 and discard any pending operation.
Division by zero must display Error rather than Infinity or NaN.
```

[Review the saved changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md). If edits are pending review, select Keep to retain them or Undo to revert them. Keep clears pending review; the files are already saved to your workspace.

Don't assume the generated function names or internal structure match another calculator implementation. Judge the app against the acceptance criteria.
