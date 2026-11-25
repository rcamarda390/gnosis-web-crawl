---
title: "Semantic Highlight Guide: Semantic coloring in Color Themes"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/semantic-highlight-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Semantic Highlight Guide: Semantic coloring in Color Themes."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-semantic-highlight-guide.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-semantic-highlight-guide-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-semantic-highlight-guide-5.md
---

# Semantic Highlight Guide

> Source: https://code.visualstudio.com/api/language-extensions/semantic-highlight-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Semantic Highlight Guide: Semantic coloring in Color Themes.

## Semantic coloring in Color Themes

Two new properties have been added to the Color Theme file format in order to support highlighting based on semantic tokens.

The property semanticHighlighting defines whether the theme is ready for highlighting using semantic tokens. It is false by default, but we encourage all themes to enable it. The property is used when the setting editor.semanticHighlighting.enabled is set to configuredByTheme.

The property semanticTokenColors allows a theme to define new coloring rules that match against the semantic token types and modifiers that are emitted by the semantic token providers.

```jsonc
{
  "name": "Red Theme",
  "tokenColors": [
    {
      "scope": "comment",
      "settings": {
        "foreground": "#dd0000",
        "fontStyle": "italic"
      }
    }
  ],
  "semanticHighlighting": true,
  "semanticTokenColors": {
    "variable.readonly:java": "#ff0011"
  }
}
```

variable.readonly:java is called a selector and has the form (*|tokenType)(.tokenModifier)*(:tokenLanguage)?.

The value describes the style if the rule matches. It is either a string, representing the foreground color, or an object, in the form { foreground: string, bold: boolean, italic: boolean, underline: boolean } or { foreground: string, fontStyle: string } as used for TextMate theme rule in tokenColors.

The foreground needs to follow a color format as described in [Color formats](by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md). Transparency is not supported.

Here are other examples of selectors and styles:

- "*.declaration": { "bold": true } // all declarations are bold
- "class:java": { "foreground": "#0f0", "italic": true } // classes in java

If no rule matches or the theme has no semanticTokenColors section (but semanticHighlighting enabled), VS Code uses the Semantic Token Scope Map to evaluate a TextMate scope for the given semantic token. That scope is matched against the themes TextMate theming rules in tokenColors.

## Semantic token scope map

In order to make semantic highlighting work for themes that have not defined any specific semantic rules and to serve as fallback for custom token types and modifiers, VS Code maintains a map from semantic token selectors to TextMate scopes.

If a theme has semantic highlighting enabled, but does not contain a rule for the given semantic token, these TextMate scopes are used to find a TextMate theming rule instead.

## Predefined TextMate scope mappings

The following table lists the currently predefined mappings.

| Semantic Token Selector       | Fallback TextMate Scope                   |
| ----------------------------- | -------------------------------- |
| namespace|entity.name.namespace|
| type|entity.name.type|
| type.defaultLibrary|support.type|
| struct|storage.type.struct|
| class|entity.name.type.class|
| class.defaultLibrary|support.class|
| interface|entity.name.type.interface|
| enum|entity.name.type.enum|
| function|entity.name.function|
| function.defaultLibrary|support.function|
| method|entity.name.function.member|
| macro|entity.name.function.preprocessor|
| variable|variable.other.readwrite , entity.name.variable|
| variable.readonly|variable.other.constant|
| variable.readonly.defaultLibrary|support.constant|
| parameter|variable.parameter|
| property|variable.other.property|
| property.readonly|variable.other.constant.property|
| enumMember|variable.other.enummember|
| event|variable.other.event|
