---
title: "Terminal Appearance: Ligatures"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/appearance.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Appearance: Ligatures."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-appearance.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-appearance-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-appearance-4.md
---

# Terminal Appearance

> Source: https://code.visualstudio.com/docs/terminal/appearance.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Appearance: Ligatures.

## Ligatures

Terminal [ligatures](https://en.wikipedia.org/wiki/Ligature_(writing)) allow rendering multiple characters as one. You can enable ligatures in the terminal by configuring the setting(terminal.integrated.fontLigatures.enabled)  setting, provided that the terminal font family (setting(terminal.integrated.fontFamily)) supports them.

Enabling ligatures will combine certain sets of characters into one, for example >= into the greater than or equals sign

### Font feature settings

When ligatures are enabled, it's also possible to set a detailed list of font feature settings in the format of the [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings) CSS property. This gives you more fine-grained control over how ligatures are rendered. For example, disabling the standard calt ligatures and enabling a particular font variant looks something like "calt" off, "ss03". For a list of variants supported by the font, consult the font's documentation.

### Fallback ligatures

When a font supports ligatures but VS Code does not support parsing the font in question, you can either disable GPU acceleration or specify a list of character sequences to manually join to make ligatures.

By default, the fallback ligatures are a list of common ligatures used in coding. Fine-tune the list by configuring the setting(terminal.integrated.fontLigatures.fallbackLigatures) setting. For example:

```json
// Only use ligatures for `ff`, `fi` and `fl`
"terminal.integrated.fontLigatures.fallbackLigatures": [
    "ff",
    "fi",
    "fl"
]
```

## GPU acceleration

The terminal features two different renderers, each of which has different trade-offs:

- WebGL renderer - True GPU acceleration.
- DOM renderer - A fallback renderer that's much slower but has great compatibility.

GPU acceleration driven by the WebGL renderer is enabled in the terminal by default. This helps the terminal work faster and display at a high FPS by significantly reducing the time the CPU spends rendering each frame.

The default setting(terminal.integrated.gpuAcceleration) value of auto tries the WebGL renderer and if it fails will fall back to the DOM renderer. When on Linux VMs, browsers that don't support WebGL, or machines with outdated drivers, WebGL may not work properly.

## Custom glyphs

When GPU acceleration is enabled, custom rendering, rather than the font, improves how some characters display in the terminal. The following unicode ranges are supported:

- Box Drawing (U+2500-U+257F)
- Block Elements (U+2580-U+259F)
- Braille Patterns (U+2800-U+28FF)
- Powerline Symbols (U+E0A0-U+E0D4, Private Use Area)
- Progress Indicators (U+EE00-U+EE0B, Private Use Area)
- Git Branch Symbols (U+F5D0-U+F60D, Private Use Area)
- Symbols for Legacy Computing (U+1FB00-U+1FBFF)

This also means that the configured font does not need to include these characters, as well as having them draw pixel perfect and where appropriate will stretch to the size of the entire cell.

Below are all ~800 supported characters in the above ranges:

Box drawing, block characters and some Powerline symbols fill the entire cell in the terminal

This feature can be disabled by setting setting(terminal.integrated.customGlyphs) to false.

## Rescaling ambiguous width glyphs

Some unicode characters have an ambiguous width where the backend and frontend of the terminal may not agree on the size. When GPU acceleration is enabled and this ambiguity occurs, the glyph will be rescaled horizontally to fit in a single cell and prevent overlapping.

For example, the below image features roman numeral characters that are squashed into a single cell:

VIII and XII characters would be rescaled horizontally so as to not overlap with following characters. They feature a thinner stroke width when this happens due to the scaling

This feature can be disabled by setting setting(terminal.integrated.rescaleOverlappingGlyphs) to false, which would result in the following overlapped rendering:

When off, the VIII and XII characters may overlap the following characters
