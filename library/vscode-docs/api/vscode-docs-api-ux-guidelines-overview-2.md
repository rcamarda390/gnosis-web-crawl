---
title: "UX Guidelines: Items"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/ux-guidelines/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use UX Guidelines: Items."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-overview.md
---

# UX Guidelines

> Source: https://code.visualstudio.com/api/ux-guidelines/overview.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use UX Guidelines: Items.

## Items

Extensions can add items to the various containers listed above.

Overview of Visual Studio Code containers elements

### View

[Views](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-views.md) can be contributed in the form of a [Tree View](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-views.md), [Welcome View](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-views.md), or [Webview View](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-webviews.md) and can be dragged around to other areas of the interface.

### View Toolbar

Extensions can expose View-specific [actions](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-views.md) that appear as buttons on a View Toolbar.

### Sidebar Toolbar

Actions scoped to an entire View Container can also be exposed in the [Sidebar Toolbar](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-sidebars.md).

### Editor Toolbar

Extensions can contribute [Editor Actions](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-editor-actions.md) scoped to an editor directly in the Editor Toolbar.

### Panel Toolbar

The [Panel Toolbar](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-panel.md) can expose options scoped to the currently selected View. For example the Terminal view exposes actions to add a new terminal, split the view layout, and more. Switching to the Problems view exposes a different set of actions.

### Status Bar Item

On the left, [Status Bar Items](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-status-bar.md) are scoped to the entire Workspace. On the right, items are scoped to the active file.

## Common UI Elements

### Command Palette

Extensions can contribute Commands that appears in the [Command Palette](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-command-palette.md) to quickly execute some functionality.

Overview of the Command Palette element

### Quick Pick

[Quick Picks](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-quick-picks.md) capture a user's input in several different ways. They can ask for a single selection, multiple selections, or even freeform text input.

Overview of the Quick Pick element

### Notifications

[Notifications](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-notifications.md) are used to communicate information, warning, and error messages to users. They can also be used to indicate progress.

Overview of the Notification element

### Webviews

[Webviews](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-webviews.md) can be used to display custom content and functionality for use cases that go beyond VS Code's "native" API.

Overview of the Webview element

### Context Menus

In contrast to the Command Palette's consistent location, [Context Menus](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-context-menus.md) give users the ability to perform actions or configure something from a specific location.

Overview of the Context Menu element

### Walkthroughs

[Walkthroughs](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-walkthroughs.md) provide a consistent experience for onboarding users to an extension via a multi-step checklist featuring rich content.

Overview of the Walkthrough API

### Settings

[Settings](by-subject/vscode-docs/api/vscode-docs-api-ux-guidelines-settings.md) enable users to configure options relevant to the extension.

Overview of the Settings page
