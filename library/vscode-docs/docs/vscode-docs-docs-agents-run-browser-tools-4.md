---
title: "Use browser tools with agents: Write effective browser prompts"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/browser-tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use browser tools with agents: Write effective browser prompts."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools-3.md
---

# Use browser tools with agents

> Source: https://code.visualstudio.com/docs/agents/run/browser-tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use browser tools with agents: Write effective browser prompts.

## Write effective browser prompts

Describe an observable outcome so the agent knows what to exercise and how to decide whether the task is complete. Include:

* How to start the application and which URL to open.
* The user journey to follow.
* The expected result.
* Important edge cases or viewport sizes.
* Whether the agent should fix discovered problems.
* The checks the agent should repeat after a fix.

The following patterns cover common browser workflows.

<details>
<summary>Build and verify a feature</summary>

```prompt
Implement the profile form from the requirements. Start the app and use the browser to verify that valid changes save, invalid input shows an error, and cancel restores the original values. Fix any issues and verify the complete flow again.
```

</details>

<details>
<summary>Reproduce and fix a bug</summary>

```prompt
Open http://localhost:3000 and reproduce this issue: submitting the checkout form twice creates duplicate orders. Find the cause, fix it, and repeat the same browser steps to verify that only one order is created.
```

</details>

<details>
<summary>Review responsive behavior</summary>

```prompt
Open the dashboard and inspect it at desktop and mobile viewport sizes. Verify that the navigation remains usable and no content overflows. Fix layout issues and capture screenshots of the final result.
```

</details>

<details>
<summary>Check accessibility</summary>

```prompt
Review the sign-in page for accessible names, heading structure, and keyboard operation. Exercise the form without a mouse, fix issues you find, and verify the flow again.
```

</details>

Browser tools provide interactive validation during an agent session. Keep repeatable Playwright or other automated tests in your repository when the checks need to run consistently in continuous integration or guard against regressions.

## Privacy and enterprise controls

VS Code provides controls over browser access:

* You explicitly approve sharing a browser tab that you opened.
* Agent-opened tabs use isolated ephemeral storage.
* In untrusted workspaces, the integrated browser always uses ephemeral storage.
* Administrators can turn off browser tools with the BrowserChatTools policy.
* Administrators can use agent network filtering to restrict the domains that agent tools can reach.

Learn more about [approvals and permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md), [browser session storage](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md), and [enterprise controls for AI](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

## Troubleshoot browser tools

<details>
<summary>Why are browser tools missing?</summary>

Verify that setting(workbench.browser.enableChatTools) is turned on. Then open Configure Tools in the chat input and select the tools under Built-in > Browser. An organization policy can also turn off these tools.

</details>

<details>
<summary>Why can't the agent access my signed-in page?</summary>

Pages opened by an agent use an isolated session and don't inherit your sign-in state. Open the page in the integrated browser and use Share with Agent to grant access to that authenticated tab.

</details>

<details>
<summary>Why did the agent open a separate browser tab?</summary>

An agent opens its own isolated tab unless you share an existing tab. When an open tab matches the requested domain and port, VS Code can prompt you to share it instead.

</details>

<details>
<summary>Why can't the agent reach a domain?</summary>

Agent network filtering or an organization policy might block the domain. Check the error in the tool call and contact your administrator if the setting is managed by your organization.

</details>

## Next steps

* Follow the [build and validate a web app with browser tools tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-browser-agent-testing-guide.md).
* Learn about the [integrated browser](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md).
* Explore [testing with AI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md).
* Learn [how tools work in the agent loop](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools.md).
