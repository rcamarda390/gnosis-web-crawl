---
title: "Webview API"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/webview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Webview API."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview-2.md
---

# Webview API

> Source: https://code.visualstudio.com/api/extension-guides/webview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webview API.

The webview API allows extensions to create fully customizable views within Visual Studio Code. For example, the built-in Markdown extension uses webviews to render Markdown previews. Webviews can also be used to build complex user interfaces beyond what VS Code's native APIs support.

Think of a webview as an iframe within VS Code that your extension controls. A webview can render almost any HTML content in this frame, and it communicates with extensions using message passing. This freedom makes webviews incredibly powerful, and opens up a whole new range of extension possibilities.

Webviews are used in several VS Code APIs:

- With Webview Panels created using createWebviewPanel. In this case, Webview panels are shown in VS Code as distinct editors. This makes them useful for displaying custom UI and custom visualizations.
- As the view for a [custom editor](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors.md). Custom editors allow extensions to provide a custom UI for editing any file in the workspace. The custom editor API also lets your extension hook into editor events such as undo and redo, as well as file events such as save.
- In [Webview views](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) that are rendered in the sidebar or panel areas. See the [webview view sample extension](https://github.com/microsoft/vscode-extension-samples/tree/main/webview-view-sample) for more details.

This page focuses on the basic webview panel API, although almost everything covered here applies to the webviews used in custom editors and webview views as well. Even if you are more interested in those APIs, we recommend reading through this page first to familiarize yourself with the webview basics.

## Links

- [Webview sample](https://github.com/microsoft/vscode-extension-samples/blob/main/webview-sample/README.md)
- [Custom Editors documentation](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors.md)
- [Webview View sample](https://github.com/microsoft/vscode-extension-samples/tree/main/webview-view-sample)

### VS Code API Usage

- [window.createWebviewPanel](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)
- [window.registerWebviewPanelSerializer](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)

## Should I use a webview?

Webviews are pretty amazing, but they should also be used sparingly and only when VS Code's native API is inadequate. Webviews are resource heavy and run in a separate context from normal extensions. A poorly designed webview can also easily feel out of place within VS Code.

Before using a webview, please consider the following:

- Does this functionality really need to live within VS Code? Would it be better as a separate application or website?

- Is a webview the only way to implement your feature? Can you use the regular VS Code APIs instead?

- Will your webview add enough user value to justify its high resource cost?

Remember: Just because you can do something with webviews, doesn't mean you should. However, if you are confident that you need to use webviews, then this document is here to help. Let's get started.
