---
title: "Extending Workbench"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-capabilities/extending-workbench.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Extending Workbench."
relates_to:
---

# Extending Workbench

> Source: https://code.visualstudio.com/api/extension-capabilities/extending-workbench.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Extending Workbench.

"Workbench" refers to the overall Visual Studio Code UI that encompasses the following UI components:

- Title Bar
- Activity Bar
- Side Bar
- Panel
- Editor Group
- Status Bar

VS Code provides various APIs that allow you to add your own components to the Workbench. For example, in the image below:

workbench-contribution

- Activity Bar: The [Azure App Service extension](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-azureappservice) adds a View Container
- Side Bar: The built-in [NPM extension](https://github.com/microsoft/vscode/tree/main/extensions/npm) adds a Tree View to the Explorer View
- Editor Group: The built-in [Markdown extension](https://github.com/microsoft/vscode/tree/main/extensions/markdown-language-features) adds a Webview next to other editors in the Editor Group
- Status Bar: The [VSCodeVim extension](https://marketplace.visualstudio.com/items?itemName=vscodevim.vim) adds a Status Bar Item in the Status Bar

## Views Container

With the [contributes.viewsContainers](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) Contribution Point, you can add new Views Containers that display next to the five built-in Views Containers. Learn more at the [Tree View](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view.md) topic.

## Tree View

With the [contributes.views](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) Contribution Point, you can add new Views that display in any of the View Containers. Learn more at the [Tree View](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-tree-view.md) topic.

## Timeline

Add file, folder, and workspace history to the built-in Timeline view with a TimelineProvider or WorkspaceTimelineProvider. Your entries appear alongside other history sources, such as Git and Local History. Learn how to register providers and add item actions in the [Timeline API guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline.md).

## Webview

Webviews are highly customizable views built with HTML/CSS/JavaScript. They display next to text editors in the Editor Group areas. Read more about Webview in the [Webview guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md).

## Status Bar Item

Extensions can create custom [StatusBarItem](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) that display in the Status Bar. Status Bar Items can show text and icons and run commands on click events.

- Show text and icons
- Run a command on click

You can learn more by reviewing the [Status Bar extension sample](https://github.com/microsoft/vscode-extension-samples/tree/main/statusbar-sample).
