---
title: "Theme Color"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/theme-color.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Theme Color."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-theme-color-2.md
---

# Theme Color

> Source: https://code.visualstudio.com/api/references/theme-color.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Theme Color.

You can customize your active Visual Studio Code [color theme](by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md) with the workbench.colorCustomizations user [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

```json
{
  "workbench.colorCustomizations": {
    "activityBar.background": "#00AA00"
  }
}
```

Note: If you want to use an existing color theme, see [Color Themes](by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md) where you'll learn how to set the active color theme through the Preferences: Color Theme dropdown (kb(workbench.action.selectTheme)).

Theme colors are available as CSS variables in [webviews](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md), and [an extension](https://marketplace.visualstudio.com/items?itemName=connor4312.css-theme-completions) is available which provides IntelliSense for them.

## Color formats

Color values can be defined in the RGB color model with an alpha channel for transparency. As format, the following hexadecimal notations are supported: #RGB, #RGBA, #RRGGBB and #RRGGBBAA. R (red), G (green), B (blue), and A (alpha) are hexadecimal characters (0-9, a-f or A-F). The three-digit notation (#RGB) is a shorter version of the six-digit form (#RRGGBB) and the four-digit RGB notation (#RGBA) is a shorter version of the eight-digit form (#RRGGBBAA). For example #e35f is the same color as #ee3355ff.

If no alpha value is defined, it defaults to ff (opaque, no transparency). If alpha is set to 00, the color is fully transparent.

Some colors should not be opaque in order to not cover other annotations. Check the color descriptions to see to which colors this applies.

## Contrast colors

The contrast colors are typically only set for high contrast themes. If set, they add an additional border around items across the UI to increase the contrast.

- contrastActiveBorder: An extra border around active elements to separate them from others for greater contrast.
- contrastBorder: An extra border around elements to separate them from others for greater contrast.

## Base colors

- focusBorder: Overall border color for focused elements. This color is only used if not overridden by a component.
- foreground: Overall foreground color. This color is only used if not overridden by a component.
- disabledForeground: Overall foreground for disabled elements. This color is only used if not overridden by a component.
- widget.border: Border color of widgets such as Find/Replace inside the editor.
- widget.shadow: Shadow color of widgets such as Find/Replace inside the editor.
- selection.background: Background color of text selections in the workbench (for input fields or text areas, does not apply to selections within the editor and the terminal).
- descriptionForeground: Foreground color for description text providing additional information, for example for a label.
- errorForeground: Overall foreground color for error messages (this color is only used if not overridden by a component).
- icon.foreground: The default color for icons in the workbench.
- sash.hoverBorder: The hover border color for draggable sashes.

## Window border

The theme colors for VS Code window border.

- window.activeBorder: Border color for the active (focused) window.
- window.inactiveBorder: Border color for the inactive (unfocused) windows.

The window border colors are only supported on macOS and Linux (not Windows) and only when the custom title bar is enabled ("window.titleBarStyle": "custom").

## Modern UI colors

These colors customize workbench surfaces and controls when the modern UI is enabled.
