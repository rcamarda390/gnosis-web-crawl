---
title: "GitHub Codespaces: Browser-based editor"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/codespaces.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use GitHub Codespaces: Browser-based editor."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-codespaces.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-codespaces-3.md
---

# GitHub Codespaces

> Source: https://code.visualstudio.com/docs/remote/codespaces.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitHub Codespaces: Browser-based editor.

## Browser-based editor

You also have a free, lightweight Visual Studio Code experience entirely in the browser. The web-based editor lets you browse source code repositories from GitHub safely and quickly and make lightweight code changes. You can open any repository, fork, or pull request in the editor, which has many of the features of VS Code, including search and syntax highlighting. If you want to run or debug your code, you can switch to the cloud-hosted environment or the VS Code desktop.

To access this browser-based editor, you can go to your repo on github.com and press kbstyle(.) (period key) or change the URL of your repository to github.dev/org/repo, replacing github.com with github.dev.

Limitation: You may not be able to use the web-based editor if you are running your browser with Incognito mode or have ad blockers enabled.

>Note: This editor is currently in Technical Preview. You can try it out today and provide feedback at [https://github.co/browser-editor-feedback](https://github.co/browser-editor-feedback).

## Known limitations and adaptations

While working with Codespaces and specifically VS Code in the web, there are certain limitations to keep in mind. Some of these limitations have workarounds or adaptations in place to provide a consistent development experience.

For several issues (especially keyboard shortcuts or those listed with a workaround for the desktop), you can install and use a Codespace as a [progressive web application](https://learn.microsoft.com/microsoft-edge/progressive-web-apps-chromium) (PWA).

Installing Codespaces as PWA in Microsoft Edge

## Known limitations and adaptations (cont. 1)

| Issue | Reason | Workaround |
|-|-|-|
| kbstyle(Ctrl+Shift+P) won't launch the Command Palette in Firefox. | kbstyle(Ctrl+Shift+P) is reserved in Firefox. | Use kbstyle(F1) to launch the Command Palette. |
| Certain default keyboard shortcuts (for debugging) are different in the web. | Since the browser may already have an action registered for those keyboard shortcuts, we adjust the default for VS Code in the web. | Use the adjusted defaults. They appear on tooltip hovers over the debug actions. <ul><li> Step over is kbstyle(Alt+F10) (instead of kbstyle(F10)) on all browsers.</li><li> Step into in the web is kbstyle(Alt+F11) (instead of kbstyle(F11)) on Windows browsers.</li></ul> |
| kbstyle(F11) for debugging does not work on macOS in web or desktop.  | This is a known, non-browser specific limitation. More information can be found in [issue #5102](https://github.com/microsoft/vscode/issues/5102). | Disable kbstyle(F11) to show desktop on macOS.<ul><li> Go to: System Preferences > Keyboard > Shortcuts </li><li> Uncheck the Show Desktop F11 option </li></ul> |
| kbstyle(Ctrl+N) for new file doesn't work in web. | kbstyle(Ctrl+N) opens a new window instead. | kbstyle(Ctrl+N) for new file works in the desktop. |
| kbstyle(Ctrl+W) for closing an editor doesn't work in web. | kbstyle(Ctrl+W) closes the current tab in browsers. | kbstyle(Ctrl+W) works in the desktop. |
| kbstyle(Ctrl+Shift+B) will not toggle the favorites bar in the browser. | Codespaces overrides this and redirects to the "Build" menu in the Command Palette. | No current workarounds. |
| Dragging and dropping files from VS Code to a Codespace (and vice versa) does not work. | You can see more context in [issue #115535](https://github.com/microsoft/vscode/issues/115535). | There are a couple of options: <ul><li> You can right-click the file in your Codespace to download it to your local machine. </li><li> You can drag files to your Codespace from the File Explorer. </li></ul> |
