---
title: "Integrated browser"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/integrated-browser.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrated browser."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-2.md
---

# Integrated browser

> Source: https://code.visualstudio.com/docs/debugtest/integrated-browser.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrated browser.

The integrated browser enables you to open and interact with web pages directly inside VS Code. Use it to preview web applications, test authentication flows, and comment on page elements to give agents precise feedback.

Screenshot of the integrated browser in VS Code displaying a web page.

## Open the browser

There are several ways to open the integrated browser:

* Run the Browser: Open Integrated Browser command from the Command Palette (kb(workbench.action.showCommands)).
* Select View > Browser from the menu bar, or use the kb(workbench.action.browser.openOrList) keyboard shortcut.
* Select the globe button in the VS Code title bar. Use the setting(workbench.browser.showInTitleBar) setting to control whether the globe button appears.
* Select a localhost link anywhere in VS Code, like the terminal or chat. This behavior is enabled by default. To change it, see Use an external browser.
* Ask an agent to open or interact with a web page. See Browser tools for agents.
* Start a debug session with the editor-browser debug type. See Debugging.

You can open multiple browser instances simultaneously, each in its own editor tab. When a browser tab is already open, the View > Browser menu item and the title bar globe button open the tab management Quick Pick instead of creating a new browser tab.

## Open local files

In VS Code, open local HTML pages (.html and .htm) and saved web archives (.mhtml and .mht) directly in the integrated browser. File extension matching is case-insensitive.

Open a supported file in one of these ways:

* In the Explorer, right-click the file and select Open in Integrated Browser.
* Right-click the file's editor tab and select Open in Integrated Browser.
* With the file open in the editor, select the Open in Integrated Browser (globe) button in the editor toolbar.

For files stored on another machine, see Open remote HTML files. Other virtual workspace resources aren't supported.

## Open remote HTML files

feature(integrated-browser-remote)

Preview HTML files in SSH, WSL, or Dev Container workspaces without copying them to your computer or starting a web server. In the installed Agents window, you can also preview files from a remote agent host.

1. Enable setting(workbench.browser.enableRemoteProxy) and keep setting(workbench.browser.dataStorage) set to default. Remote files don't load in tabs that use global storage.

1. Open the remote workspace, or select the session on the remote agent host that contains the file.

1. Right-click the HTML file in the Explorer or the session's files view and select Open in Integrated Browser. You can also use the Open in Integrated Browser button in the file's editor toolbar.

The address bar shows a file:// URL with the remote path. The page and its referenced resources are read from that host. Check the remote indicator to confirm the intended host. A file:// URL entered in a remotely connected tab also refers to the remote machine, not your local disk.

Remote file access is checked against trusted folders on that host. In a remote editor window in Restricted Mode, trust the project folder before previewing its HTML files.

If you explicitly open a local HTML file in a remote window, such as by dragging it from your operating system's file manager, it still loads from your computer. The address bar indicator identifies it as a local file.
