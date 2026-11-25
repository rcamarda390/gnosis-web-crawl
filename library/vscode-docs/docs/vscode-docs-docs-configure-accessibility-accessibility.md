---
title: "Accessibility"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Accessibility."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility-2.md
---

# Accessibility

> Source: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Accessibility.

Visual Studio Code has many features to help make the editor accessible to all users. Zoom levels and High Contrast colors improve editor visibility, keyboard-only navigation supports use without a mouse, and the editor is optimized for screen readers.

## Zoom

You can adjust the zoom level in VS Code with the View > Appearance > Zoom commands.  Each Zoom command increases or decreases the zoom level by 20 percent.

* View > Appearance > Zoom In (kb(workbench.action.zoomIn)) - increase the zoom level.
* View > Appearance > Zoom Out (kb(workbench.action.zoomOut)) - decrease the zoom level.
* View > Appearance > Reset Zoom (kb(workbench.action.zoomReset)) - reset the zoom level to 0.

>Note: If you are using a magnifier, hold down the kbstyle(Alt) key while viewing the hover to move the cursor over the hover.

Zoomed in editor

### Persisted zoom level

When you adjust the zoom level with the View > Appearance > Zoom In / Out commands, the zoom level is persisted in the setting(window.zoomLevel) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). The default value is 0. Each increment above or below 0 represents zooming 20% in or out. You can also enter decimals to adjust the zoom level with a finer granularity.

## Accessibility help

The command Open Accessibility Help kb(editor.action.accessibilityHelp) opens a help menu based on the current context. It currently applies to the editor, terminal, notebook, Chat view, and Inline Chat features.

You can dismiss the accessibility help menu or open additional documentation from within the help menu.

When triggered in an editor, a dialog appears that explains how to enable screen reader mode explicitly, tab focus mode and other details

## High Contrast theme

VS Code supports a High Contrast color theme on all platforms.  Use File > Preferences > Theme > Color Theme (kb(workbench.action.selectTheme)) to display the Select Color Theme dropdown and select the High Contrast theme.

High Contrast Theme

## Color vision accessibility

You can search for extensions in Visual Studio Marketplace that are compatible with color vision deficiency. Use the Extensions view kb(workbench.view.extensions) and search for "color blind" to populate relevant options.

Visual Studio Marketplace in VS Code UI

Once you have installed a color theme from the Marketplace, you can change the [color theme](by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md) with File > Preferences > Theme > Color Theme kb(workbench.action.selectTheme).

Dropdown for Select Color Theme

### Recommended themes for color vision accessibility

* [GitHub](https://marketplace.visualstudio.com/items?itemName=GitHub.github-vscode-theme) - Accessible to most forms of color blindness and matches the themes in GitHub's settings.
* [Gotthard](https://marketplace.visualstudio.com/items?itemName=janbiasi.gotthard-theme) - Optimized for approximately 20 programming languages.
* [Blinds](https://marketplace.visualstudio.com/items?itemName=tankashing.blinds-theme) - Created for people with deuteranopia, featuring a high contrast color ratio.
* [Greative](https://marketplace.visualstudio.com/items?itemName=Greative.greative) - Considers both color blindness and light sensitivity.
* [Pitaya Smoothie](https://marketplace.visualstudio.com/items?itemName=trallard.pitaya-smoothie) - Accessible to most forms of color blindness and compliant with [WCAG 2.1 criteria for color contrast](https://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-contrast.html).
* [365 Day & Night](https://marketplace.visualstudio.com/items?itemName=mickaellherminez.365-daynight-vscode-theme-ext) - A Light, Dark, High Contrast, and High Contrast Light theme for every month, checked with protanopia, deuteranopia, and tritanopia simulations and [WCAG 2.2 criteria for color contrast](https://www.w3.org/TR/WCAG22/#contrast-minimum).
