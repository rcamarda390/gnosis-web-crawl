---
title: "Language Configuration Guide: Indentation Rules"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/language-configuration-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Language Configuration Guide: Indentation Rules."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-configuration-guide.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-language-configuration-guide-2.md
---

# Language Configuration Guide

> Source: https://code.visualstudio.com/api/language-extensions/language-configuration-guide.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Language Configuration Guide: Indentation Rules.

## Indentation Rules

indentationRules defines how the editor should adjust the indentation of current line or next line when you type, paste, and move lines.

```json
{
  "indentationRules": {
    "increaseIndentPattern": "^((?!\\/\\/).)*(\\{[^}\"'`]*|\\([^)\"'`]*|\\[[^\\]\"'`]*)$",
    "decreaseIndentPattern": "^((?!.*?\\/\\*).*\\*/)?\\s*[\\)\\}\\]].*$"
  }
}
```

For example, if (true) { matches increaseIndentPattern, then if you press kbstyle(Enter) after the open bracket {, the editor will automatically indent once, and your code will end up as:

```javascript
if (true) {
  console.log();
```

In addition to increaseIndentPattern and decreaseIndentPattern, there are two other indentation rules:

- indentNextLinePattern - If a line matches this pattern, then only the next line after it should be indented once.
- unIndentedLinePattern - If a line matches this pattern, then its indentation should not be changed and it should not be evaluated against the other rules.

If there is no indentation rule set for the programming language, the editor will indent when the line ends with an open bracket and outdent when you type a closing bracket. The bracket here is defined by brackets.

Notice that editor.formatOnPaste setting is controlled by the [DocumentRangeFormattingEditProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) and not affected by auto indentation.

## On Enter Rules

onEnterRules defines a list of rules that will be evaluated when kbstyle(Enter) is pressed in the editor.

```json
{
  "onEnterRules": [{
    "beforeText": "^\\s*(?:def|class|for|if|elif|else|while|try|with|finally|except|async).*?:\\s*$",
    "action": { "indent": "indent" }
  }]
}
```

When pressing kbstyle(Enter), the text before, after, or one line above the cursor is checked against the following properties:

- beforeText (mandatory). A regular expression that matches the text before the cursor (limited to the current line).
- afterText. A regular expression that matches the text after the cursor (limited to the current line).
- previousLineText. A regular expression that matches the text one line above the cursor.

If all the specified properties match, the rule is considered to match and no further onEnterRules will be evaluated. An onEnterRule can specify the following actions:

- indent (mandatory). One of none, indent, outdent, indentOutdent.
  - none means that the new line will inherit the indentation of the current line.
  - indent means that the new line will be indented relative to the current line.
  - outdent means that the new line will be unindented relative to the current line.
  - indentOutdent means that two new lines will be inserted, one indented and the second one outdented.
- appendText. A string that will be appended after the new line and after the indentation.
- removeText. The number of characters to remove from the new line's indentation.
