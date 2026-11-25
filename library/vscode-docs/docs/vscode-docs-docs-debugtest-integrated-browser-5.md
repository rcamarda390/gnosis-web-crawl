---
title: "Integrated browser: Comment on elements"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/integrated-browser.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrated browser: Comment on elements."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser-6.md
---

# Integrated browser

> Source: https://code.visualstudio.com/docs/debugtest/integrated-browser.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrated browser: Comment on elements.

## Comment on elements

Add comments to specific page elements to give an agent precise, element-level feedback. Unlike adding an element as context, a comment associates your instructions with the selected element. You can comment on multiple elements before you send the prompt.

1. Open the integrated browser and navigate to your web app.
1. Open the Add to Chat dropdown in the browser toolbar and select Comment on Elements, or press kb(workbench.action.browser.addElementCommentToChat).
1. Select an element on the page.
1. Enter your feedback and press kbstyle(Enter), or select Add Comment.
1. Repeat the previous two steps to comment on more elements.
1. In the chat input, add any overall instructions and send the prompt.

## Add a screenshot

Capture a screenshot of the page and attach it as an image to your chat prompt. Use this to ask about layout issues, get feedback on a design, or show the current state of your web app. The screenshot is captured before the chat panel opens, so it reflects the page as you see it.

The Add to Chat dropdown in the browser toolbar offers three capture modes:

| Mode | Description |
|------|-------------|
| Add Screenshot to Chat | Capture the current browser viewport. |
| Add Area Screenshot to Chat | Drag to select a rectangular area of the page, then capture only that region. |
| Add Full Page Screenshot to Chat feature(integrated-browser-full-page-screenshot) | Capture the entire scrollable page, including content beyond the current viewport. |

Each mode is also available as a Browser: command in the Command Palette.

Before sending the prompt, [mark up the attached screenshot](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md) to highlight a layout issue or crop it to the relevant area.

> [!NOTE]
> To enable the full page screenshot mode, set setting(workbench.browser.experimentalUserTools.enabled) to true.

## Add console logs

Capture the console output from the current page and attach it as context to your chat prompt. This is useful for debugging runtime errors or unexpected behavior in your web app.

Select Add Console Logs to Chat from the browser toolbar or run the Browser: Add Console Logs to Chat command.

Learn more about [adding context to chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md).

## Permissions

The integrated browser supports per-site permissions, similar to a traditional browser. When a page requests a permission, VS Code prompts you to allow or deny the request for the current site.

Pages can request access to web APIs such as:

* Geolocation.
* Camera and microphone.
* Sensors, such as the accelerometer.
* Clipboard.
* Devices, such as Bluetooth, USB, Serial, and HID devices.

To manage permissions for the current site, select the browser toolbar menu, and then select Site Permissions.

## Session storage

Control how the integrated browser stores session data such as cookies, logins, localStorage, and cache with the setting(workbench.browser.dataStorage) setting.

| Mode | Description |
|------|-------------|
| default | Uses global storage for local browsing and workspace storage for remote browsing. |
| global | Data persists and is shared across all browser tabs and workspaces. |
| workspace | Data persists within a workspace but is isolated between workspaces. |
| ephemeral | Data is not shared between tabs or persisted. Similar to incognito mode. |

To clear stored data, select the menu in the browser toolbar and choose Clear Storage (Global) or Clear Storage (Workspace) depending on your current storage mode. Reload the browser tab after clearing storage to apply the changes.

> [!NOTE]
> In untrusted workspaces, the browser always uses ephemeral mode regardless of the setting, to protect your data.
