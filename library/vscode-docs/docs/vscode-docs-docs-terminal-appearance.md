---
title: "Terminal Appearance"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/appearance.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Appearance."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-appearance-2.md
---

# Terminal Appearance

> Source: https://code.visualstudio.com/docs/terminal/appearance.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Appearance.

The look of Visual Studio Code's terminal can be customized extensively.

An example of a custom UI, using Powerline and Nerd Font symbols in the prompt and a custom workbench theme

_[Sapphire](https://marketplace.visualstudio.com/items?itemName=tyriar.theme-sapphire) theme with custom [Starship](https://starship.rs/) prompt using the font [Hack](https://sourcefoundry.org/hack/) with [Nerd Font](https://www.nerdfonts.com/) symbols_

## Text style

Text in the terminal can be customized with the following settings:

- setting(terminal.integrated.fontFamily): The font family to use, this takes a string in the format that fontFamily in CSS takes. For example, "'Fira Code', monospace" will configure Fira Code as the primary font and monospace as the fallback when it lacks glyphs.
- setting(terminal.integrated.fontSize): Changes the font size of text in the terminal.
- setting(terminal.integrated.letterSpacing): Configures additional horizontal spacing between characters in pixels.
- setting(terminal.integrated.lineHeight): Configures additional vertical spacing between characters as a multiplier of the regular line height. For example, 1.1 will add 10% additional vertical space.
- setting(terminal.integrated.fontWeight): Configures the font weight of "normal" text.
- setting(terminal.integrated.fontWeightBold): Configures the font weight of "bold" text.
- setting(terminal.integrated.fontRendering) _(Experimental)_: On macOS high-DPI displays, set this to grayscale to make terminal text appear sharper. Use inherit to keep the system font-rendering behavior.
- terminal.integrated.fontLigatures.*: Configure ligatures.

## Powerline symbols and Nerd Fonts

[Powerline](https://powerline.readthedocs.io) fonts are special patched fonts that contain additional characters that can be used in the terminal. VS Code's terminal renders some of the Powerline symbols without needing to configure a font, but if more glyphs are desired, configure a Powerline font with the font family setting. Powerline fonts typically end in " for Powerline", the following setting is an example of how to configure a DejaVu Sans Mono that has been patched:

```json
"editor.fontFamily": "'DejaVu Sans Mono for Powerline'"
```

Nerd Fonts work the same and typically have a " NF" suffix, the following is an example of how to configure Hack's nerd fonts variant:

```json
"terminal.integrated.fontFamily": "'Hack NF'"
```

## Terminal cursor

The terminal cursor style and whether it blinks can be customized with the following settings:

- setting(terminal.integrated.cursorStyle): Defines the shape of the cursor, can be block, line or underline.
- setting(terminal.integrated.cursorWidth): How wide in pixels the cursor should be when the cursor style is set to line.
- setting(terminal.integrated.cursorBlinking): Whether the cursor should blink when the terminal is focused.
- setting(terminal.integrated.cursorStyleInactive): Defines the shape of the cursor, can be outline, block, line, underline or none.

## Customizing tabs

Terminal tabs appear on the right of the terminal view when there are two or more terminals by default, showing the active terminal in the view header when there is only one.

A blank terminal without tabs and then with tabs displayed for three terminals

## Visibility

The default visibility is designed to save horizontal space, but may not be desirable. How tabs are presented can be configured with the following settings:

- setting(terminal.integrated.tabs.hideCondition): When to hide the tabs to the right, set to never to always show them.
- setting(terminal.integrated.tabs.showActiveTerminal): When to show the active terminal in the terminal view header.
- setting(terminal.integrated.tabs.showActions): When to show the active terminal's actions in the view header.
- setting(terminal.integrated.tabs.location): Whether the tabs should be shown on the left or right of the terminal.
- setting(terminal.integrated.tabs.enabled): Whether to use tabs, disabling will show the original dropdown view.
