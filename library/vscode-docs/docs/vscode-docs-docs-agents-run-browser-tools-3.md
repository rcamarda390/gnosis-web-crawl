---
title: "Use browser tools with agents: Give feedback from a web page"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/browser-tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use browser tools with agents: Give feedback from a web page."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools-4.md
---

# Use browser tools with agents

> Source: https://code.visualstudio.com/docs/agents/run/browser-tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use browser tools with agents: Give feedback from a web page.

## Give feedback from a web page

The integrated browser lets you point to the rendered result instead of describing a visual or runtime problem only in text. You can select page content, attach diagnostic information, and give element-level instructions for the agent to implement.

Use the Add to Chat actions in the browser toolbar to provide:

* Page elements: select a rendered element and attach its HTML, CSS, and optional screenshot.
* Element comments: select one or more elements and associate a specific change request with each one.
* Screenshots: capture the current viewport, a selected area, or the full page.
* Console logs: attach runtime errors and other console output.

For example, give feedback on multiple parts of a page and then let the agent validate its work:

1. Open your application in the integrated browser.
1. Open the Add to Chat dropdown and select Comment on Elements.
1. Select the navigation menu and enter Collapse this navigation into a menu button on narrow screens.
1. Select the form and enter Align these fields and show validation errors below each input.
1. Add any overall instructions in the chat input and send the prompt.
1. Ask the agent to implement the feedback and use browser tools to verify the result at desktop and mobile viewport sizes.

You can also select Share with Agent to let the agent continue interacting with the same page, including its current browser state. This creates a collaborative loop: you identify a problem in the rendered application, the agent implements the change, and browser tools verify the result.

For detailed procedures and browser settings, see [adding browser context to AI chat](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md).

## Compare browser and chat context workflows

Browser tools are different from manually adding browser content to a chat prompt:

| Workflow | Who controls the browser | Best for |
|----------|--------------------------|----------|
| Browser tools | The agent navigates and interacts autonomously. | End-to-end validation and iterative fixes. |
| Add to Chat | You select elements, screenshots, or console logs to attach to a prompt. | Pointing out a specific visual or runtime issue. |
| Share with Agent | You grant the agent access to an existing browser tab. | Authenticated or stateful browser sessions. |

Use the Add to Chat actions when you want to choose the exact browser context yourself. Learn more about [adding browser context to chat](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md).
