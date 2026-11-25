---
title: "Visual Studio Code for the Web: Browser support"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/vscode-web.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code for the Web: Browser support."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-web.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-web-5.md
---

# Visual Studio Code for the Web

> Source: https://code.visualstudio.com/docs/remote/vscode-web.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code for the Web: Browser support.

## Browser support

You can use VS Code for the Web in the latest versions of Chrome, Edge, Firefox, and Safari. Older versions of each browser may not work - we only guarantee support for the latest version.

> Tip: One way to check the compatible browser version is to look at the version of [Playwright](https://playwright.dev/) currently used for testing VS Code and review its supported browser versions. You can find the currently used Playwright version in the VS Code repo's [package.json](https://github.com/microsoft/vscode/blob/main/package.json) file at devDependencies/@playwright/test. Once you know the Playwright version, for example 1.37, you can then review the Browser Versions section in their [Release notes](https://playwright.dev/docs/release-notes).

Webviews might appear differently or have some unexpected behavior in Firefox and Safari. You can view issue queries in the VS Code GitHub repo to track issues related to specific browsers, such as with the [Safari label](https://github.com/microsoft/vscode/labels/safari) and [Firefox label](https://github.com/microsoft/vscode/labels/firefox).

There are additional steps you can take to improve your browser experience using VS Code for the Web. Review the Additional browser setup section for more information.

## Mobile support

You can use VS Code for the Web on mobile devices, but smaller screens may have certain limitations.

## Keyboard shortcuts

Certain keyboard shortcuts may also work differently in the web.

| Issue | Reason |
|-|-|
| kb(workbench.action.showCommands) won't launch the Command Palette in Firefox. | kb(workbench.action.showCommands) is reserved in Firefox. <br> As a workaround, use kbstyle(F1) to launch the Command Palette. |
| kb(workbench.action.files.newUntitledFile) for new file doesn't work in web. | kb(workbench.action.files.newUntitledFile) opens a new window instead. <br> As a workaround, you can use kbstyle(Ctrl+Alt+N) (kbstyle(Cmd+Alt+N) on macOS). |
| kb(workbench.action.closeActiveEditor) for closing an editor doesn't work in web. | kb(workbench.action.closeActiveEditor) closes the current tab in browsers. <br> As a workaround, you can use kbstyle(Ctrl+Shift+Alt+N) (kbstyle(Cmd+Shift+Alt+N) on macOS). |
| kb(workbench.action.tasks.build) will not toggle the favorites bar in the browser. | VS Code for the Web overrides this and redirects to the "Build" menu in the Command Palette. |
| kbstyle(Alt+Left) and kbstyle(Alt+Right) should navigate within the editor but may incorrectly trigger tab history navigation. | If focus is outside the editor, these shortcuts trigger tab history navigation instead. |

## Additional browser setup

There are additional browser configuration steps you can take when working with VS Code in a browser.

### Opening new tabs and windows

In certain cases, you may need to open a new tab or window while working in VS Code for the Web. VS Code might ask you for permission to access the clipboard when reading from it. Depending on your browser, you may grant access to the clipboard or otherwise allow for pop-up windows in different ways:

* Chrome, Edge, Firefox: Search for "site permissions" in your browser's settings, or look for the following option in the address bar on the right:

Allow clipboard access in the browser

* Safari: In the Safari browser, go to Preferences... > Websites > Pop-up Windows > the domain you're accessing (for example, vscode.dev), and select Allow from the dropdown.
