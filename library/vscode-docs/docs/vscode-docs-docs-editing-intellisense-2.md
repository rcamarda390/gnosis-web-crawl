---
title: "IntelliSense: Types of completions (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/intellisense.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use IntelliSense: Types of completions (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense-3.md
---

# IntelliSense

> Source: https://code.visualstudio.com/docs/editing/intellisense.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IntelliSense: Types of completions (cont. 1).

## Types of completions (cont. 1)

| Icon | Name | Symbol type |
| ---- | ---- | ----------- |
| <i class="codicon codicon-symbol-method" style="color:#b180d7"></i> | Methods and Functions | method, function, constructor  |
| <i class="codicon codicon-symbol-variable" style="color:#75beff"></i> | Variables | variable |
| <i class="codicon codicon-symbol-field" style="color:#75beff"></i> | Fields | field |
| <i class="codicon codicon-symbol-parameter"></i> | Type parameters | typeParameter |
| <i class="codicon codicon-symbol-constant"></i> | Constants | constant |
| <i class="codicon codicon-symbol-class" style="color:#ee9d28"></i> | Classes | class |
| <i class="codicon codicon-symbol-interface" style="color:#75beff"></i> | Interfaces | interface |
| <i class="codicon codicon-symbol-structure"></i> | Structures | struct |
| <i class="codicon codicon-symbol-event" style="color:#ee9d28"></i> | Events | event |
| <i class="codicon codicon-symbol-operator"></i> | Operators | operator |
| <i class="codicon codicon-symbol-namespace"></i> | Modules | module |
| <i class="codicon codicon-symbol-property"></i> | Properties and Attributes | property |
| <i class="codicon codicon-symbol-enum" style="color:#ee9d28"></i> | Enumerations | enum |
| <i class="codicon codicon-symbol-enum-member" style="color:#75beff"></i> | Enumeration members | enumMember |
| <i class="codicon codicon-symbol-reference"></i> | References | reference |
| <i class="codicon codicon-symbol-keyword"></i> | Keywords | keyword |
| <i class="codicon codicon-symbol-file"></i> | Files | file |
| <i class="codicon codicon-symbol-folder"></i> | Folders | folder |
| <i class="codicon codicon-symbol-color"></i> | Colors | color |
| <i class="codicon codicon-symbol-ruler"></i> | Unit | unit |
| <i class="codicon codicon-symbol-snippet"></i> | Snippet prefixes | snippet |
| <i class="codicon codicon-symbol-text"></i> | Words | text |

## Customizing IntelliSense

You can customize your IntelliSense experience in settings and keyboard shortcuts.

## Settings

The settings shown below are the default settings. You can change these settings in the [Settings editor](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) (kb(workbench.action.openSettings)).

```javascript
{
    // Controls if quick suggestions should show up while typing
    "editor.quickSuggestions": {
        "other": true,
        "comments": false,
        "strings": false
    },

     // Controls whether suggestions should be accepted on commit characters. For example, in JavaScript, the semi-colon (`;`) can be a commit character that accepts a suggestion and types that character.
    "editor.acceptSuggestionOnCommitCharacter": true,

    // Controls if suggestions should be accepted on 'Enter' - in addition to 'Tab'. Helps to avoid ambiguity between inserting new lines or accepting suggestions. The value 'smart' means only accept a suggestion with Enter when it makes a textual change
    "editor.acceptSuggestionOnEnter": "on",

    // Controls the delay in ms after which quick suggestions will show up.
    "editor.quickSuggestionsDelay": 10,

    // Controls if suggestions should automatically show up when typing trigger characters
    "editor.suggestOnTriggerCharacters": true,

    // Controls if pressing tab inserts the best suggestion and if tab cycles through other suggestions
    "editor.tabCompletion": "off",

    // Controls whether sorting favours words that appear close to the cursor
    "editor.suggest.localityBonus": true,

    // Controls how suggestions are pre-selected when showing the suggest list
    "editor.suggestSelection": "first",

    // Enable word based suggestions
    "editor.wordBasedSuggestions": "matchingDocuments",

    // Enable parameter hints
    "editor.parameterHints.enabled": true,
}
```
