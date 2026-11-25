---
title: "Integrated browser: Browse over remote connections"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/integrated-browser.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrated browser: Browse over remote connections."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-7.md
---

# Integrated browser

> Source: https://code.visualstudio.com/docs/debugtest/integrated-browser.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrated browser: Browse over remote connections.

## Browse over remote connections

feature(integrated-browser-remote)

The integrated browser can proxy its http and https traffic through a remote workspace or a remote agent host. This lets you preview apps and reach services on the remote machine without forwarding a port to your local machine first.

To enable remote proxying, enable the setting(workbench.browser.enableRemoteProxy) setting. Keep setting(workbench.browser.dataStorage) at default to select the storage mode automatically. Tabs that use global storage always use the local network and are never proxied.

When proxying is active, a remote indicator appears in the browser address bar.

## Remote workspaces

When you work in a [remote workspace](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md), such as a Dev Container, SSH host, WSL, or GitHub Codespace, browser traffic uses that workspace's remote connection.

Remote workspace proxying affects the browser in the following ways:

* Localhost links: With remote proxying enabled, selecting a localhost link opens the original remote URL. With the setting disabled, the link opens the forwarded local URL instead.

* file:// URLs: In a remotely connected browser tab, file URLs read files from the remote machine's trusted folders, not your local disk. See Open remote HTML files.

* Agent-opened tabs: Browser tabs that an agent opens are also proxied and open at the correct remote URL.

## Browse through a remote agent host

In the Agents window, browser tabs can use the network of the session's remote VS Code agent host. Supported connections include SSH, dev tunnels, WSL, and Dev Containers.

With remote proxying enabled:

1. Connect to a [remote agent host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) and start a session with a project folder.
1. Start a web app on the remote host.
1. Open the app in the integrated browser with its original localhost URL, such as http://localhost:3000.
1. Check that the remote indicator in the address bar identifies the session's host.
1. To let the agent interact with the app, select Share with Agent in the browser toolbar and confirm sharing. You can also ask the agent to open its own page.

Browser tabs retain their original host when you switch sessions. When an agent opens a page, the page uses that agent's host, even if another session is active.

For tabs you open with default storage, cookies and localStorage persist across sessions for the same project folder and host, including linked worktrees. Data is separate for different folders or hosts. Agent-opened pages use separate, in-memory storage per chat by default.

If the host disconnects, the indicator reports the disconnected state and the tab doesn't fall back to the local network. Reconnect the host and reload the page to resume browsing. Turning off remote proxying makes newly opened tabs use the local network.

> [!NOTE]
> Both the client and remote host need to support agent-host browser proxying. If the indicator reports that the host doesn't support proxying, update both to current versions of VS Code. Cloud sandboxes and other non-VS Code agent hosts aren't supported.

## Use with the Live Preview extension

The Live Preview extension can use the integrated browser for previewing web pages. Enable the setting(livePreview.useIntegratedBrowser) setting to use it as the default preview browser.

## Browser tools for agents

Browser tools give agents an interactive feedback loop for web development. An agent can open a page, exercise a user flow, inspect page content and console errors, take screenshots, fix problems, and verify its changes without an external MCP server.

Browser tools are different from adding context to AI chat. The Add to Chat actions let you manually pick page elements, capture screenshots, or attach console logs as context for a chat prompt. Browser tools let agents autonomously interact with web pages to complete tasks.

Learn how to [use browser tools with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md), including how the feedback loop works, which tools are available, and how to write effective browser prompts.
