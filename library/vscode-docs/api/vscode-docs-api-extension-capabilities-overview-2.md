---
title: "Extension Capabilities Overview: Workbench Extensions"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-capabilities/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extension Capabilities Overview: Workbench Extensions."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-capabilities-overview.md
---

# Extension Capabilities Overview

> Source: https://code.visualstudio.com/api/extension-capabilities/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extension Capabilities Overview: Workbench Extensions.

## Workbench Extensions

[Workbench Extensions](by-subject/vscode-docs/api/vscode-docs-api-extension-capabilities-extending-workbench.md) extend the VS Code Workbench UI. Add new right-click actions to the File Explorer, or even build a custom explorer using VS Code's [TreeView](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view.md) API. And if your extension needs a fully customized user interface, use the [Webview API](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md) to build your own document preview or UI using standard HTML, CSS, and JavaScript.

Extension Ideas

- Add custom context menu actions to the File Explorer.
- Create a new, interactive TreeView in the Side Bar.
- Define a new Activity Bar view.
- Show new information in the Status Bar.
- Render custom content using the WebView API.
- Contribute Source Control providers.

## Debugging

You can take advantage of VS Code's [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) functionality by writing [Debugger Extensions](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-debugger-extension.md) that connect VS Code's debugging UI to a specific debugger or runtime.

Extension Ideas

- Connect VS Code's debugging UI to a debugger or runtime by contributing a [Debug Adapter implementation](https://microsoft.github.io/debug-adapter-protocol/implementors/adapters/).
- Specify the languages supported by a debugger extension.
- Provide rich IntelliSense and hover information for the debug configuration attributes used by the debugger.
- Provide debug configuration snippets.

On the other hand, VS Code also offers a set of [Debug Extension API](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md), with which you can implement debug-related functionality on top of any VS Code debugger, in order to automate users' debugging experience.

Extension Ideas

- Start debug sessions based on dynamically created debug configurations.
- Track the lifecycle of debug sessions.
- Create and manage breakpoints programmatically.

## UX Guidelines

To help make your extension fit seamlessly into the VS Code user interface, refer to the [UX Guidelines](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-overview.md), where you'll learn the best practices for creating extension UI and conventions for following the preferred VS Code workflows.

## Restrictions

There are certain restrictions we impose upon extensions. Here are the restrictions and their purposes.

### No DOM Access

Extensions have no access to the DOM of VS Code UI. You cannot write an extension that applies custom CSS to VS Code or adds an HTML element to VS Code UI.

At VS Code, we're continually trying to optimize use of the underlying web technologies to deliver an always available, highly responsive editor and we will continue to tune our use of the DOM as these technologies and our product evolve. To ensure that extensions cannot interfere with the stability and performance of VS Code, and that we can continue to improve the DOM of VS Code without breaking existing extensions, we run extensions in an [Extension Host](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-extension-host.md) process and prevent direct access to the DOM.

### No custom style sheets

A custom style sheet provided by users or extensions would work against the DOM structure and class names. These are not documented as we consider them internal. To evolve, refactor, or improve VS Code, we need the freedom to make changes to the user interface. Any change to the DOM can break existing custom style sheets, resulting in frustration for style sheet providers and a bad user experience with UI glitches coming from the broken style sheet.

Instead, VS Code aims to provide a well-designed extension API supporting UI customizations. The API is documented, comes with tooling and samples, and is kept stable across all upcoming releases of VS Code.
