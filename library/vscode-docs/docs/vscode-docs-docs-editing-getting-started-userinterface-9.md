---
title: "User interface: Tabs"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User interface: Tabs."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-10.md
---

# User interface

> Source: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User interface: Tabs.

## Tabs

VS Code shows open items with tabs (tabbed headings) in the title area above the editor. When you open a file, a new tab is added for that file. Tabs let you quickly navigate between items.

tabs hero

You can drag and drop tabs to reorder them. To perform an action on multiple tabs at once, hold down the kbstyle(Ctrl) key (kbstyle(Cmd) on macOS) and select the tabs you want to act on. To select a range of tabs, hold down the kbstyle(Shift) key and select the first and last tabs in the range.

When you have more open items than can fit in the title area, you can use the Open Editors section in the Explorer view (available through the ... button) to display a dropdown list of tabbed items.

There is also a scroll bar between the tab and editor regions to drag editors into view. You can increase the height of the scroll bar to make it easier to drag by setting Workbench > Editor: Title Scrollbar Sizing (setting(workbench.editor.titleScrollbarSizing)) to large. Use the setting(workbench.editor.titleScrollbarVisibility) setting to control the visibility of the scrollbar.

If you don't want to use tabs, you can disable the feature by setting the setting(workbench.editor.showTabs) setting to single:

```json
    "workbench.editor.showTabs": "single"
```

See the section below to optimize VS Code for [working without Tabs](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md).

> [!TIP]
> Double-click in the editor title area to quickly create a new tab.

## Tab ordering

By default, new tabs are added to the right of the existing tabs. You can control where you want new tabs to appear with the setting(workbench.editor.openPositioning) setting.

For example, you might like new tabbed items to appear on the left:

```json
    "workbench.editor.openPositioning": "left"
```

You can reorder tabs by dragging and dropping them.

If you'd like an editor tab to always be visible, you can pin it to the editor tab bar. Learn more about pinning tabs in the [Custom Layout](by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md) article.

The setting(workbench.editor.showTabIndex) setting enables you to show the index of each tab in the tab header. This makes it easy to see which number to use with the kbstyle(Ctrl) (kbstyle(Cmd) on macOS) + number keyboard shortcut to quickly switch to a specific tab.

## Preview mode

When you single-click or select a file in the Explorer view, it is shown in a preview mode and reuses an existing tab (preview tab). This is useful if you are quickly browsing files and don't want every visited file to have its own tab. When you start editing the file or use double-click to open the file from the Explorer, a new tab is dedicated to that file.

Preview mode is indicated by italics in the tab heading:

preview mode

If you prefer not to use preview mode and always create a new tab, you can control the behavior with these settings:

* setting(workbench.editor.enablePreview) - to globally enable or disable preview editors
* setting(workbench.editor.enablePreviewFromQuickOpen) - to enable or disable preview editors when opened from Quick Open

## Wrapped tabs

To see more editor tabs, you can use the wrapped tab layout, where editor tabs wrap to fill multiple rows above the editor region. Enable wrapped tabs with the Workbench > Editor: Wrap Tabs (setting(workbench.editor.wrapTabs)) setting.

Wrapped editor tabs filling two rows about the editor region
