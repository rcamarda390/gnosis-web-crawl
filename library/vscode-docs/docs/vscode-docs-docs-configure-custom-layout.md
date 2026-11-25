---
title: "Custom Layout"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/custom-layout.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom Layout."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout-2.md
---

# Custom Layout

> Source: https://code.visualstudio.com/docs/configure/custom-layout.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom Layout.

Visual Studio Code comes with a simple user interface and convenient default layout. At the same time, VS Code provides options and settings to let you customize the UI layout to suit your preferences and work style. In this topic, we'll highlight various UI customizations so you can display views, editors, and panels in the way that's most productive for you.

This article starts by discussing Workbench customizations to rearrange UI elements such as the side bars, views, and panels. Later in the article, we'll cover customization of the Editor region with editor groups, split editors, and editor tabs.

> [!NOTE]
> If you are new to VS Code, you may want to start with the [user interface overview](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) or take a look at the [Tips and Tricks](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks.md) article.

## Layout density

feature(modern-ui)

Use layout density to control the spacing around major parts of the editor window. First, enable setting(workbench.experimental.modernUI). Then, select the Customize Layout control in the title bar and choose an option under Layout Density:

* Default: use the standard spacing between and within panels.
* Compact: remove spacing between panels and reduce the spacing within panels.

Your selection applies immediately and persists when you restart VS Code. To reset the density to Default, along with the other layout settings, select Restore Defaults in Customize Layout.

You can also configure the density in the Settings editor with setting(window.density.layout).

## Primary Side Bar

By default, the Primary Side Bar is located on the left of the workbench and shows views such as the Explorer, Search, and Source Control views. You can quickly switch between views by selecting the icons in the Activity Bar.

Explorer view opened in the Primary Side Bar, located on the left of the screen.

To change the position of the Primary Side Bar, you can:

* Right-click the Activity Bar and select Move Primary Side Bar Right
* Run View: Toggle Primary Side Bar Position to switch the Primary Side Bar right and left
* Use the View > Appearance > Move Primary Side Bar Right menu item
* Set the Workbench > Side Bar: Location (setting(workbench.sideBar.location)) setting to right in the [Settings editor](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md)

## Secondary Side Bar

By default, VS Code shows views in the Primary Side Bar located to the left of the editor region. It can be useful to see two views open at the same time. To do this, you can use the Secondary Side Bar to show views opposite the Primary Side Bar. The Secondary Side Bar is always positioned opposite the Primary Side Bar, regardless if you switched the position of the Primary Side Bar.

When you first open a folder or multi-root workspace, the Secondary Side Bar is shown by default. In an empty window, it's hidden by default. You can configure this behavior with the setting(workbench.secondarySideBar.defaultVisibility) setting.

The following image shows the Explorer view in the Primary Side Bar and the Copilot Chat view in the Secondary Side Bar:

Explorer view in the Primary Side Bar and Copilot Chat view in the Secondary Side Bar.

If the Secondary Side Bar is hidden, you can show it by using the layout controls in the VS Code title bar. If the layout controls are not visible, right-click the VS Code title bar and select Layout Controls.

Title bar buttons to toggle main UI elements, with hover on Toggle Secondary Side Bar.

Alternatively, you can also open the Secondary Side Bar as follows:

* Run the View: Toggle Secondary Side Bar Visibility command (or press kb(workbench.action.toggleAuxiliaryBar))
* Use the View > Appearance > Secondary Side Bar menu item

At any time, you can drag and drop views and panels into the Primary or Secondary Side Bar. VS Code will remember the layout of views and panels across your sessions.

Drag and drop views and panels between the Primary and Secondary Side Bar

> [!NOTE]
> You can reset views and panels back to their default locations with the View: Reset View Locations command.
