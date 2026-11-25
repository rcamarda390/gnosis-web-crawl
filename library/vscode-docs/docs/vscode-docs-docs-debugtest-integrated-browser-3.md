---
title: "Integrated browser: Open tabs"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/integrated-browser.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrated browser: Open tabs."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-4.md
---

# Integrated browser

> Source: https://code.visualstudio.com/docs/debugtest/integrated-browser.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrated browser: Open tabs.

## Open tabs

On a new browser tab that hasn't navigated to a page, the suggestions picker also lists your other open browser tabs. Select a tab to switch to it. VS Code closes the new tab and activates the one you selected.

## Recents and history

When you open a new browser tab, the suggestions picker shows a Recents group with the three most recent pages that you navigated to explicitly, such as by typing a URL. Pages that you reached by following a link don't appear in Recents.

As you type in the address bar, a History group shows up to six matching pages from your browser history. Select the remove icon on a suggestion to delete that page from your history.

To browse or search your full history, see Browser history.

## Browser history

The integrated browser keeps a history of the pages you visit so you can revisit them later. History is available in all session storage modes except ephemeral.

To open the history view, press kb(workbench.action.browser.showHistory) or run the Browser: History command from the Command Palette. You can also add a History button to the browser toolbar from the toolbar overflow menu.

The history view lists visited pages grouped by day, with the most recent pages first. Type in the input to filter the list by page title or URL, then select a page to navigate to it.

To remove pages from your history:

* Select the Remove from History button on an individual entry.
* Select the Clear Entries for This Day button on a day heading to remove all pages from that day.
* Select the Clear All History button at the top of the view to remove your entire history.

Clearing browser storage also clears the history for that storage scope.

History is tracked separately for each storage scope. Global sessions share history across workspaces, while each workspace session keeps its own history.

By default, the browser keeps up to 200 history items per storage scope and removes the oldest entries when the limit is reached. Use the setting(workbench.browser.maxHistoryEntries) setting to change the limit. Set it to 0 to disable history.

## Tab management

Use the Browser: Quick Open Browser Tab... command (kb(workbench.action.browser.quickOpen)) to quickly switch between open browser tabs. The Quick Pick lists all open tabs grouped by editor group, and you can type to filter by tab name or URL.

From the Quick Pick, you can:

* Select a tab to switch to it
* Select New Integrated Browser Tab to open a new browser tab
* Select the close button on a tab to close it
* Select the Close All button to close all browser tabs

You can also close browser tabs with the following commands:

| Command | Description |
|---------|-------------|
| Browser: Close All Browser Tabs | Close all browser tabs across all editor groups. |
| Browser: Close All Browser Tabs in Group | Close all browser tabs in the current editor group. |

The Close All Browser Tabs option is also available in the right-click context menu on browser editor tabs.

## Tab placement

Use the setting(workbench.browser.newTabPlacement) setting to control where new browser tabs open, so you can keep browser tabs separate from your code editors. The setting supports the following values:

| Value | Description |
|-------|-------------|
| activeGroup | Browser tabs open in the active editor group. This is the default. |
| sideGroup | Browser tabs open in a dedicated group to the side. This group is locked so that only browser tabs open there. |
| window | Browser tabs open in a dedicated auxiliary window. This window group is also locked to only browser tabs. |

You can still reorganize tabs as needed. Pages opened from an existing tab, for example by selecting a link with kbstyle(Ctrl+click), open in the same group as the parent tab.

## Developer Tools

Toggle the browser's Developer Tools from the browser toolbar to inspect elements, view console output, and debug page issues.
