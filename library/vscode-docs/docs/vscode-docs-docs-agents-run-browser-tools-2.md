---
title: "Use browser tools with agents: Choose a browser session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/browser-tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use browser tools with agents: Choose a browser session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools-3.md
---

# Use browser tools with agents

> Source: https://code.visualstudio.com/docs/agents/run/browser-tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use browser tools with agents: Choose a browser session.

## Choose a browser session

The agent can open a new page in an isolated session, or you can share a browser page that you opened. Choose based on whether the task needs your existing browser state.

| Session | Data available to the agent | Best for |
|---------|-----------------------------|----------|
| Agent-opened page | A private, in-memory session that doesn't share cookies or storage with your other browser tabs. | Local apps, public pages, and unauthenticated flows. |
| Page shared by you | The existing session for that tab, including its cookies, storage, and sign-in state. | Authenticated or stateful flows that require your existing session. |

### Let the agent open a page

Ask the agent to open a URL or test a running application. Pages opened by the agent use isolated ephemeral sessions, which protects the data in your other browser tabs.

In the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md), browser tabs are isolated per session. An agent can only read and interact with tabs that belong to its session.

### Share an existing page

By default, an agent can't access browser pages that you opened. To grant access to a page:

1. Open the page in the [integrated browser](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md).
1. Select Share with Agent in the browser toolbar.
1. Confirm that you want to share the page.
1. Ask the agent to read or interact with the page.

A visual indicator shows that the page is shared. Select Share with Agent again to revoke access immediately.

> [!NOTE]
> For sites that use HTTP Basic authentication, enter your credentials yourself in the browser's sign-in dialog. Agents can answer JavaScript page dialogs, but can't submit credentials to the HTTP Basic sign-in dialog.

If an agent needs access to an unshared tab, it can ask you to share one. In autopilot mode, VS Code declines these requests automatically to protect your privacy.

## Use Chrome or Edge with browser use (Preview)

Use browser use when a task needs a site you're signed in to in Google Chrome or Microsoft Edge, rather than the integrated browser. Browser use is available for Copilot harness sessions that run on your own machine.

Before you start, install the [GitHub Copilot browser extension](https://chromewebstore.google.com/detail/github-copilot/hblomdgalaelcilcdepgohfcogjiijhe) in Chrome or Edge and make sure Node.js 22 or later is on your PATH.

1. Enable setting(chat.agentHost.browserUse.enabled), which is off by default, and restart VS Code.

1. In a Copilot chat, run /plugin enable browser-use.

1. Start a new session and ask the agent to use Chrome or Edge for your task.

If the agent can't connect to your browser, run /browser-use:doctor to check your setup.

## Test apps on remote agent hosts

feature(integrated-browser-remote)

In the Agents window, agents can test apps through their session's remote host without forwarding the app's port to your local machine. Enable [remote browser proxying](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md), then ask the agent to start the app and open its original localhost URL.

For example:

```prompt
Start the app on this session's remote host, open its localhost URL in the integrated browser, and test the sign-up flow. Fix any issues and verify the result.
```

You can also open the remote app yourself and select Share with Agent to let the agent test the same page.
