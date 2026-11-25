---
title: "Themes: Editor semantic highlighting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/themes.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Themes: Editor semantic highlighting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes-4.md
---

# Themes

> Source: https://code.visualstudio.com/docs/configure/themes.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Themes: Editor semantic highlighting.

## Editor semantic highlighting

Some languages (currently: TypeScript, JavaScript, Java) provide semantic tokens. Semantic tokens are based on the language service's symbol understanding and are more accurate than the syntax tokens coming from the TextMate grammars that are driven by regular expressions. The semantic highlighting that is computed from the semantic tokens goes on top of syntax highlighting and can correct and enrich the highlighting as seen in the following example:

The "Tomorrow Night Blue" color theme without semantic highlighting:

without semantic highlighting

The "Tomorrow Night Blue" color theme with semantic highlighting:

with semantic highlighting

Notice the color differences based on language service symbol understanding:

* line 10: languageModes is colored as a parameter.
* line 11: Range and Position are colored as classes and document as a parameter.
* line 13: getFoldingRanges is colored as a function.

The setting setting(editor.semanticHighlighting.enabled) serves as the main control on whether semantic highlighting is applied. It can have values true, false, and configuredByTheme.

* true and false turn semantic highlighting on or off for all themes.
* configuredByTheme is the default and lets each theme control whether semantic highlighting is enabled or not. All the themes that ship with VS Code (for example, the "Dark+" default) have semantic highlighting enabled by default.

You can override the theme setting by:

```json
"editor.semanticTokenColorCustomizations": {
    "[Rouge]": {
        "enabled": true
    }
}
```

When semantic highlighting is enabled and available for a language, it is up to the theme to configure whether and how semantic tokens are colored. Some semantic tokens are standardized and map to well-established TextMate scopes. If the theme has a coloring rule for these TextMate scopes, the semantic tokens are rendered with that color, without the need for any additional coloring rules.

## Editor semantic highlighting (cont. 1)

Additional styling rules can be configured in editor.semanticTokenColorCustomizations:

```json
"editor.semanticTokenColorCustomizations": {
    "[Rouge]": {
        "enabled": true,
        "rules": {
            "*.declaration": { "bold": true }
        }
    }
}
```

To see what semantic tokens are computed and how they are styled, you can use the scope inspector (Developer: Inspect Editor Tokens and Scopes), which displays information for the text at the current cursor position.

scope inspector

If semantic tokens are available for the language at the given position and enabled by theme, the inspect tool shows a section semantic token type. The section shows the semantic token information (type and any number of modifiers) and the styling rules that apply.

More information on semantic tokens and styling rule syntax can be found in the [Semantic Highlighting Guide](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-semantic-highlight-guide.md).

## Create your own Color Theme

Creating and publishing a theme extension is easy. Customize your colors in your user settings then generate a theme definition file with the Developer: Generate Color Theme From Current Settings command.

VS Code's Yeoman [extension generator](by-subject/vscode-docs/api/vscode-docs-api-get-started-your-first-extension.md) helps you generate the rest of the extension.

See the [Create a new Color Theme](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-color-theme.md) article in our Extension API section to learn more.

## Remove default Color Themes

If you'd like to remove some of the default themes shipped with VS Code from the Color Theme picker, you can disable them from the Extensions view (kb(workbench.view.extensions)). Select the Filter Extensions button from the top of the Extensions view, select the Built-in option, and you see a THEMES section that lists the default themes.

built-in themes

You can disable a built-in theme extension, as you would any other VS Code [extension](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) with the Disable command on the gear context menu.

disable theme
