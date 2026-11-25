---
title: "Snippets in Visual Studio Code: Grammar"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/userdefinedsnippets.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Snippets in Visual Studio Code: Grammar."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets-6.md
---

# Snippets in Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/userdefinedsnippets.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Snippets in Visual Studio Code: Grammar.

## Grammar

Below is the EBNF ([extended Backus-Naur form](https://en.wikipedia.org/wiki/Extended_Backus-Naur_form)) for snippets. With \ (backslash), you can escape $, }, and \. Within choice elements, the backslash also escapes comma and pipe characters. Only the characters required to be escaped can be escaped, so $ should not be escaped within these constructs and neither $ nor } should be escaped inside choice constructs.

```
any         ::= tabstop | placeholder | choice | variable | text
tabstop     ::= '$' int
                | '${' int '}'
                | '${' int  transform '}'
placeholder ::= '${' int ':' any '}'
choice      ::= '${' int '|' text (',' text)* '|}'
variable    ::= '$' var | '${' var '}'
                | '${' var ':' any '}'
                | '${' var transform '}'
transform   ::= '/' regex '/' (format | text)+ '/' options
format      ::= '$' int | '${' int '}'
                | '${' int ':' '/upcase' | '/downcase' | '/capitalize' | '/camelcase' | '/pascalcase' | '/snakecase' | '/kebabcase' '}'
                | '${' int ':+' if '}'
                | '${' int ':?' if ':' else '}'
                | '${' int ':-' else '}' | '${' int ':' else '}'
regex       ::= JavaScript Regular Expression value (ctor-string)
options     ::= JavaScript Regular Expression option (ctor-options)
var         ::= [_a-zA-Z] [_a-zA-Z0-9]*
int         ::= [0-9]+
text        ::= .*
if          ::= text
else        ::= text
```

## Using TextMate snippets

You can also use existing TextMate snippets (.tmSnippets) with VS Code. See the [Using TextMate Snippets](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-snippet-guide.md) topic in our Extension API section to learn more.

## Assign keyboard shortcuts to snippets

You can create custom [keyboard shortcuts](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) to insert specific snippets. Open keybindings.json (Preferences: Open Keyboard Shortcuts File), which defines all your keyboard shortcuts, and add a keyboard shortcut passing "snippet" as an extra argument:

```json
{
  "key": "cmd+k 1",
  "command": "editor.action.insertSnippet",
  "when": "editorTextFocus",
  "args": {
    "snippet": "console.log($1)$0"
  }
}
```

The keyboard shortcut will invoke the Insert Snippet command but instead of prompting you to select a snippet, it will insert the provided snippet. You define the custom [keybinding](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) as usual with a keyboard shortcut, command ID, and optional [when clause context](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) for when the keyboard shortcut is enabled.

Also, instead of using the snippet argument value to define your snippet inline, you can reference an existing snippet by using the langId and name arguments. The langId argument selects the language for which the snippet denoted by name is inserted, e.g the sample below selects the myFavSnippet that's available for csharp-files.

```json
{
  "key": "cmd+k 1",
  "command": "editor.action.insertSnippet",
  "when": "editorTextFocus",
  "args": {
    "langId": "csharp",
    "name": "myFavSnippet"
  }
}
```

## Next steps

* [Command Line](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md) - VS Code has a rich command-line interface to open or diff files and install extensions.
* [Extension API](https://code.visualstudio.com/api) - Learn about other ways to extend VS Code.
* [Snippet Guide](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-snippet-guide.md) - You can package snippets for use in VS Code.
