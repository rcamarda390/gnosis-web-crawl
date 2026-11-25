---
title: "UX Guidelines"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/ux-guidelines/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use UX Guidelines."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-overview-2.md
---

# UX Guidelines

> Source: https://code.visualstudio.com/api/ux-guidelines/overview.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use UX Guidelines.

These guidelines cover the best practices for creating extensions that seamlessly integrate with VS Code's native interface and patterns. In these guidelines, you can expect to find:

- An outline of VS Code's overall UI architecture and elements
- Recommendations and examples for UI contributed by an extension
- Links to relevant guides and samples

Before diving into the details, it's important to understand how the various architectural UI parts of VS Code fit together and how and where your extension could contribute.

## Containers

The VS Code interface can roughly be divided into two main concepts: containers and items. Generally speaking, containers can be considered the larger sections of the VS Code interface that render one or more items:

Overview of Visual Studio Code containers elements

## Activity Bar

The [Activity Bar](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-activity-bar.md) is a core navigation surface in VS Code. Extensions can contribute items to the Activity Bar that function as [View Containers](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) that render [Views](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-views.md) in the Primary Sidebar.

## Primary Sidebar

The [Primary Sidebar](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-sidebars.md) renders one or more [Views](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-views.md). The Activity Bar and the Primary Sidebar are tightly coupled. Clicking on a contributed Activity Bar Item (read: View Container) opens up the Primary Sidebar where one or more View associated with that View Container will be rendered. A concrete example would be the Explorer. Clicking on the Explorer Item will open up the Primary Sidebar where the Folder(s), Timeline, and Outline Views are visible.

## Secondary Sidebar

The [Secondary Sidebar](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-sidebars.md) also functions as a surface for rendering a View Container with Views. Users can drag views like the Terminal or the Problems view to the Secondary Sidebar to customize their layout.

## Editor

The Editor area contains one or more Editor Groups. Extensions can contribute [Custom Editors](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) or [Webviews](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md) to open in the Editor area. They can also contribute [Editor Actions](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-editor-actions.md) to expose additional icon buttons in the Editor Toolbar.

## Panel

The [Panel](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-panel.md) is another area for exposing View Containers. By default, Views like the Terminal, Problems, and Output can be viewed in a single tab at a time in the Panel. Users can also drag views into a split layout much like they can do in the Editor. Additionally, extensions can choose to add View Containers specifically to the Panel instead of the Activity Bar/Primary Sidebar.

## Status Bar

The [Status Bar](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-status-bar.md) provides contextual information about the workspace and currently active file. It renders two groups of [Status Bar Items](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-status-bar.md).
