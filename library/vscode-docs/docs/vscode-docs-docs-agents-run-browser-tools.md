---
title: "Use browser tools with agents"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/browser-tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use browser tools with agents."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools-2.md
---

# Use browser tools with agents

> Source: https://code.visualstudio.com/docs/agents/run/browser-tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use browser tools with agents.

Browser tools give agents a visual and interactive feedback loop for web development. An agent can change your code, run the application, interact with it in the integrated browser, inspect the result, and fix problems it finds. This closed loop helps the agent verify actual behavior instead of reasoning only from source code.

Browser tools are built into Visual Studio Code and don't require an external Model Context Protocol (MCP) server. For example, you can ask:

```prompt
Start the application, open it in the browser, test the sign-up flow, and fix any issues you find. Verify the fix before finishing.
```

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Try browser tools in action">
Launch a chat prompt that starts your app, opens it in the browser, and checks for visual issues.

* [Open in VS Code](vscode://GitHub.Copilot-Chat/chat?agent=agent%26prompt=Start%20the%20app%2C%20open%20it%20in%20the%20browser%2C%20and%20take%20a%20screenshot%20of%20the%20homepage.)

</div>

## How the browser feedback loop works

When an agent uses browser tools, it can complete and verify a web development task in a continuous loop:

1. The agent changes the application code.
1. The agent starts the development server or locates the running application.
1. Browser tools open the application and interact with it.
1. The agent analyzes page content, screenshots, console errors, and interaction results.
1. The agent fixes any problems and repeats the checks.

The agent reports what it tested and the result. Review its code changes and verification results before you keep the changes.

Diagram showing the browser feedback loop

## What agents can do in the browser

Browser tools support common web development and validation tasks:

| Goal | What the agent can do |
|------|-----------------------|
| Navigate | Open pages, navigate to URLs, and follow links between routes. |
| Understand | Read page content and accessible elements, and inspect console errors. |
| Interact | Select buttons, enter text, hover over elements, drag elements, and handle dialogs. |
| Verify visually | Capture screenshots to inspect layout and the visual result. |
| Automate complex flows | Run focused Playwright code when a flow needs more control. |

The built-in browser tools include:

* Page navigation: openBrowserPage, navigatePage.
* Page content and appearance: readPage, screenshotPage.
* User interaction: clickElement, hoverElement, dragElement, typeInPage, handleDialog.
* Custom browser automation: runPlaywrightCode.

The agent chooses tools based on your prompt and the available context. You can review the tool calls and their parameters in the chat conversation.

## Get started

Browser tools are enabled by default with the setting(workbench.browser.enableChatTools) setting.

1. Start a new agent session in the Chat view or the Agents window.

1. Ask the agent to start or locate your web application, test a specific user flow, and report the result.

1. Include the expected behavior and tell the agent whether to fix and verify any problems it finds.

For example:

```prompt
Start the development server and open the app in the browser.
Add a task named "Review browser tools", mark it complete, and reload the page.
Verify that the completed task persists. If any step fails, fix the issue and repeat the flow.
```

> [!TIP]
> Select only the tools that are relevant to your task. Learn more about [selecting tools for agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).
