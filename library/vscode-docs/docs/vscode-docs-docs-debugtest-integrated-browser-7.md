---
title: "Integrated browser: Share a browser page with agents"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/integrated-browser.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrated browser: Share a browser page with agents."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-8.md
---

# Integrated browser

> Source: https://code.visualstudio.com/docs/debugtest/integrated-browser.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrated browser: Share a browser page with agents.

## Share a browser page with agents

To let an agent read and interact with a page you opened, select the Share with Agent button in the browser toolbar. A confirmation dialog asks you to approve sharing before the agent gets access.

Screenshot showing the integrated browser, highlighting the Share with Agent button. The Chat view shows that the agent can see the shared browser page.

A visual indicator on the browser tab shows that a page is currently being shared. To stop sharing, select the Share with Agent button again. This immediately revokes the agent's access to that page.

You can now ask the agent to read content from the page or interact with it. For example, you could ask "What is the title of the page?" or "Select the login button and tell me if it works."

Shared pages use your existing browser session, including cookies and login state. Pages opened by the agent use isolated ephemeral sessions, so they don't share cookies or storage with your other browser tabs.

## Agent-initiated share requests

When you have open browser tabs that are not shared, the agent can detect that unshared tabs exist and prompt you to share one. For example, if you ask "what's on this browser page?" and no tabs are shared, the agent shows a question carousel that lets you choose whether to share a tab.

When the agent tries to open a new page and you already have open tabs on the same domain, you are prompted to share an existing tab instead of opening a new one. Only tabs with a matching domain and port are listed. If you select No, the agent opens a new tab and only the new tab is shared.

In autopilot mode, share requests are automatically declined to preserve your privacy.

## Enterprise policies for browser tools

Organizations can centrally turn off browser tools or restrict which domains agent tools can reach. Learn about [enterprise controls for AI](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) and [agent network filtering](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

## Configure the integrated browser

Use the following settings to configure integrated browser behavior:

| Setting | Description |
|---------|-------------|
| setting(workbench.browser.openLocalhostLinks) | Controls whether localhost and all-interfaces links open in the integrated browser or an external browser. |
| setting(workbench.externalUriOpeners) | Maps HTTP and HTTPS URL patterns to openers, such as workbench.integratedBrowser for the integrated browser. |
| setting(workbench.externalBrowser) | Sets the browser that VS Code uses to open external HTTP and HTTPS links. |
| setting(workbench.browser.showInTitleBar) | Controls when the integrated browser button appears in the title bar. |
| setting(workbench.browser.enableChatTools) | Controls whether chat agents can use [browser tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md). |
| setting(workbench.browser.newTabPlacement) | Controls whether new browser tabs open in the active editor group, a side group, or a separate window. See Tab placement. |
| setting(workbench.browser.searchEngine) | Sets the search engine for address bar searches. See Search the web. |
| setting(workbench.browser.pageZoom) | Sets the default page zoom level for all sites. |
| setting(workbench.browser.dimOnOverlay) | Set to false to prevent dimming when temporary overlays overlap the page. The page still pauses, and notifications still dim it. |
| setting(workbench.browser.maxHistoryEntries) | Sets the maximum number of entries in browser history. Set it to 0 to turn off history. |
| setting(workbench.browser.autoReloadOnFileChange) | Controls whether the browser automatically reloads file:// pages when their files change, including supported remote files. |
| setting(workbench.browser.dataStorage) | Controls how the browser stores cookies, logins, local storage, and cache. See Session storage. |
