---
title: "Integrated browser: Debugging"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/integrated-browser.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrated browser: Debugging."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-5.md
---

# Integrated browser

> Source: https://code.visualstudio.com/docs/debugtest/integrated-browser.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrated browser: Debugging.

## Debugging

You can debug web applications directly in the integrated browser by using the editor-browser debug type in your launch.json configuration. Launch a new browser tab with the debugger attached, or attach to a tab that is already open. This works anywhere Visual Studio Code Desktop is supported, even without an external browser installed.

> [!NOTE]
> The editor-browser debug type is not yet available in the Run and Debug auto-detection flows. You need to manually add it to your launch.json file.

## Launch a debug session

To launch a new integrated browser tab and start debugging, add a launch configuration to your .vscode/launch.json file:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "editor-browser",
      "request": "launch",
      "name": "Launch in integrated browser",
      "url": "http://localhost:8000"
    }
  ]
}
```

Press kb(workbench.action.debug.start) to open the URL in the integrated browser with the debugger attached. Standard debugging features like breakpoints, stepping, and variable inspection work as expected. The browser tab closes automatically when you stop the debug session.

## Attach to an existing tab

To attach the debugger to an integrated browser tab that is already open, use an attach configuration:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "editor-browser",
      "request": "attach",
      "name": "Attach to integrated browser"
    }
  ]
}
```

When you start this configuration:

* If no integrated browser tabs are open, VS Code creates a new tab and attaches to it.
* If one tab is open, VS Code attaches to it automatically.
* If multiple tabs are open, a picker lets you choose which tab to attach to.

The browser tab stays open when you stop the debug session.

To automatically attach to a tab with a specific URL, add a urlFilter property to the configuration:

```json
{
  "type": "editor-browser",
  "request": "attach",
  "name": "Attach to localhost",
  "urlFilter": "http://localhost:3000/*"
}
```

If one tab matches the filter, VS Code attaches to it directly. If multiple tabs match, the picker shows only the filtered results.

For a full reference of launch configuration attributes, see [Browser debugging in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging.md).

## Standalone window

Move the browser to its own floating window by right-clicking the editor tab and selecting Move into New Window. Use Set Always on Top from the floating window's title bar to keep it visible.

## Add context to AI chat

The browser toolbar has an Add to Chat split button with actions that let you capture different types of context from the current page and attach them to your chat prompt. These actions are also available from the Command Palette.

## Add elements

Select elements from a web page to add them as context to your chat prompt. This is useful for getting help with specific HTML elements, CSS styles, or debugging UI issues.

1. Open the integrated browser and navigate to your web app.
1. Select the Add Element to Chat button in the browser toolbar to enter selection mode.
1. Hover over elements and select to add them to your chat prompt.

Configure what information is included:

| Setting                                          | Description                               |
|--------------------------------------------------|-------------------------------------------|
| setting(chat.sendElementsToChat.attachCSS)     | Include CSS styles for selected elements  |
| setting(chat.sendElementsToChat.attachImages)  | Include screenshots of selected elements  |
