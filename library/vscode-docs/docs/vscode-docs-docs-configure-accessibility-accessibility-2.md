---
title: "Accessibility: Customizing warning colors"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Accessibility: Customizing warning colors."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility-3.md
---

# Accessibility

> Source: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Accessibility: Customizing warning colors.

## Customizing warning colors

The default Color Theme for VS Code is Dark+. However, you can customize both the theme and property colors in the user interface.

>Note: Go to [Customize a Color Theme](by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md) for more information about overriding the colors in your current theme.

To customize the error and warning squiggles, go to File > Preferences > Settings for user settings. Search for "color customizations" to find the Workbench: Color Customizations setting, and open your user settings.json file by selecting Edit in settings.json.

JSON file settings icon

In your settings.json file, nest the following code inside the outermost curly braces. You can assign a color to each object by entering a hex code.

```json
"workbench.colorCustomizations": {
    "editorError.foreground": "#ffef0f",
    "editorWarning.foreground": "#3777ff"
}
```

In the following example, the warning color is applied when a comma is missing after a JSON item.

JSON code to alter error/warning squiggle colors

* editorError.foreground - Overrides the wavy line beneath an error.
* editorWarning.foreground - Overrides the wavy line beneath a warning.
* editorError.background - Overrides the highlight color of an error.
* editorWarning.background - Overrides the highlight color of a warning.

Assigning a color to the background of editorError and editorWarning also helps to identify potential issues. The color that you choose will highlight the respective error or warning. The colors shown in the preceding example, #ffef0f (yellow) and #37777ff (blue), are more accessible to individuals with common forms of color vision deficiencies.

## Selecting accessible colors

The accessibility of colors is subjective to the type of anomalous trichromacy (color blindness). The level of severity ranges per person and can be divided into four condition types:

|   Condition      |   Type    |
|       ---        |    ---    |
|   Deuteranopia   |   Reduced sensitivity to green light. It is the most common form of color blindness.
|   Protanopia     |   Reduced sensitivity to red light.
|   Tritanopia     |   Reduced sensitivity to blue light. This condition is considered rare.
|   Monochromia    |   The inability to see all colors, also referred to as achromatopsia. More information about the rarest form of color blindness: [Foundation for Fighting Blindness](https://www.fightingblindness.org/diseases/achromatopsia).

One of the best approaches to selecting the best colors for a specific condition is to apply complementary colors. These are colors located opposite of one another on a color wheel.

Color wheel highlighting complementary colors for regular vision, deuteranopia, protanopia, tritanopia and monochromacy

>Note: For more information on finding complementary colors, access the color-blind simulator and interactive color wheel at [Adobe Color](https://color.adobe.com/create/color-accessibility).

## Dim unfocused editors and terminals

Unfocused views can be dimmed to make it clearer where typed input will go. This is especially useful when working with multiple editor groups or terminals. Turn on this feature by setting "accessibility.dimUnfocused.enabled": true. You can control the dimness level with setting(accessibility.dimUnfocused.opacity), which takes the opacity fraction from 0.2 to 1 (default 0.75).
