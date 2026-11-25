---
title: "Webviews"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/ux-guidelines/webviews.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Webviews."
relates_to:
---

# Webviews

> Source: https://code.visualstudio.com/api/ux-guidelines/webviews.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Webviews.

If you need to display custom functionality that is beyond what the VS Code API supports, you can use [webviews](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md), which are fully customizable. It's important to understand that webviews should only be used if you absolutely need them.

✔️ Do

* Only use webviews when absolutely necessary
* Activate your extension only when contextually appropriate
* Open webviews only for the active window
* Ensure all elements in the view are themeable (see the [webview-view-sample](https://github.com/microsoft/vscode-extension-samples/blob/main/webview-view-sample/media/main.css) and [color tokens](by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md) documentation)
* Ensure your views follow [accessibility guidance](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md) (color contrast, ARIA labels, keyboard navigation)
* Use command actions in the toolbar and in the view

❌ Don't

* Use for promotions (upgrades, sponsors, etc.)
* Use for wizards
* Open on every window
* Open on extension updates (ask via a Notification instead)
* Add functionality that is unrelated to the editor or workspace
* Repeat existing functionality (Welcome page, Settings, configuration, etc.)

## Webview examples

Simple Browser

This extension opens a browser preview for the editor to the side.

Weview sample - Browser

*This example shows VS Code Web being developed right inside VS Code. A Webview panel is used to render a browser-like window.*

Pull Request

This extension shows pull requests for the repository of the workspace in a custom tree view and then uses a webview for a detail view of the pull request.

Webview sample - Pull Request

## Webview views

You can also place webviews into any view container (sidebar or panel) and these elements are called [webview views](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md). The same webview guidance applies to webview views.

Webview View

*This webview view shows content for creating a pull request that uses dropdowns, inputs, and buttons.*

## Links

* [Webview extension guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md)
* [Webview extension sample](https://github.com/Microsoft/vscode-extension-samples/tree/main/webview-sample)
* [Webview View extension sample](https://github.com/microsoft/vscode-extension-samples/tree/main/webview-view-sample)
