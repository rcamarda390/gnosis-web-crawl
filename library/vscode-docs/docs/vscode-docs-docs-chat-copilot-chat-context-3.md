---
title: "Add context to chat: Capture the VS Code window"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/chat/copilot-chat-context.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Add context to chat: Capture the VS Code window."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context-2.md
---

# Add context to chat

> Source: https://code.visualstudio.com/docs/chat/copilot-chat-context.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Add context to chat: Capture the VS Code window.

## Capture the VS Code window

On desktop, capture the whole VS Code window or a selected area without saving an image file first:

1. Select a model that supports images. Screenshot Window is only available when the selected model and session support image attachments.
1. In the chat input, select Add Context (+ icon) > Screenshot Window.
1. When the cursor becomes a camera, select anywhere in the window or press kbstyle(Enter) to capture the whole window. Drag to capture an area instead. Press kbstyle(Escape) to cancel.

The screenshot is attached to the chat input. Add a prompt describing the problem or change you want, then send it.

## Capture another app window

feature(chat-app-window-screenshots)

On desktop, attach a screenshot of another app, such as a browser or simulator, to show the agent what you're building.

1. Enable setting(chat.appWindowScreenshots.enabled) if needed. It is on by default in Insiders and off by default in Stable.
1. Focus the chat input where you want the screenshot, then switch to the app you want to capture.
1. Press kb(workbench.action.chat.attachAppWindowScreenshot). VS Code comes to the front with the screenshot attached. If you use the shortcut while VS Code is in front, it captures the app window you just left.

The shortcut works system-wide while the feature is enabled. To choose a window instead, select Add Context > Screenshot App Window, or run Chat: Pick App Window to Screenshot from the Command Palette.

On macOS, follow the setup dialog to grant Screen Recording permission, then restart VS Code. On Wayland, choose the window in the system's window picker.

> [!NOTE]
> The shortcut attaches to the chat input that last had focus. In the Agents window, this can differ from the session selected in the sessions list. Confirm the destination before sending.

## Mark up an image

On desktop, draw, add shapes, arrows, or text, and crop any image attached to the chat input. This works for screenshots and for images you paste or drop into chat.

1. Select Mark Up (pencil icon) at the end of the image attachment. Alternatively, open the image preview and select Mark Up in its toolbar.
1. Use the drawing and crop tools to highlight the relevant details.
1. Select Done to update the attached image, then add your prompt and send it.

Taking a screenshot or marking up an image doesn't send a chat request. Review the image for sensitive content before sending it.

## Add browser context

Use the [integrated browser](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md) to preview web pages and attach information from the current page to a prompt.

The browser toolbar has an Add to Chat split button with actions that let you attach different types of context from the current page to your chat prompt:

* Add Element to Chat: select HTML elements from the page to add as context, including their CSS styles and screenshots.
* Add Screenshot to Chat: capture a screenshot of the current browser viewport and attach it as an image.
* Add Console Logs to Chat: capture console output from the page and attach it as context for debugging runtime errors.

Learn how to [add browser context to chat](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md). To let an agent interact with a page instead of attaching it as prompt context, see [browser tools for agents](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md).

## Next steps

* [Adapt a prompt to your project](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples.md) with relevant files, errors, and expected results.
* [Explore a codebase](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md) and verify the explanation against source references.
* If the response misses your intent, [get the agent back on track](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md) with focused feedback or a fresh conversation.
