---
title: "Syntax Highlight Guide: Developing a new grammar extension"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/syntax-highlight-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Syntax Highlight Guide: Developing a new grammar extension."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-syntax-highlight-guide.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-syntax-highlight-guide-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-syntax-highlight-guide-5.md
---

# Syntax Highlight Guide

> Source: https://code.visualstudio.com/api/language-extensions/syntax-highlight-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Syntax Highlight Guide: Developing a new grammar extension.

## Developing a new grammar extension

To quickly create a new grammar extension, use [VS Code's Yeoman templates](by-subject/vscode-docs/api/vscode-docs-api-get-started-your-first-extension.md) to run yo code and select the New Language option:

Selecting the 'new language' template in 'yo code'

Yeoman will walk you through some basic questions to scaffold the new extension. The important questions for creating a new grammar are:

- Language id - A unique identifier for your language.
- Language name - A human-readable name for your language.
- Scope names - Root TextMate scope name for your grammar.

Filling in the 'new language' questions

The generator assumes that you want to define both a new language and a new grammar for that language. If you are creating a grammar for an existing language, just fill these in with your target language's information and be sure to delete the languages contribution point in the generated package.json.

After answering all the questions, Yeoman will create a new extension with the structure:

A new language extension

Remember, if you are contributing a grammar to a language that VS Code already knows about, be sure to delete the languages contribution point in the generated package.json.

#### Converting an existing TextMate grammar

yo code can also help convert an existing TextMate grammar to a VS Code extension. Again, start by running yo code and selecting Language extension. When asked for an existing grammar file, give it the full path to either a .tmLanguage or .json TextMate grammar file:

Converting an existing TextMate grammar

#### Using YAML to write a grammar

As a grammar grows more complex, it can become difficult to understand and maintain it as json. If you find yourself writing complex regular expressions or needing to add comments to explain aspects of the grammar, consider using yaml to define your grammar instead.

## Developing a new grammar extension (cont. 1)

Yaml grammars have the exact same structure as a json based grammar but allow you to use yaml's more concise syntax, along with features such as multi-line strings and comments.

A yaml grammar using multiline strings and comments

VS Code can only load json grammars, so yaml based grammars must be converted to json. The [js-yaml package](https://www.npmjs.com/package/js-yaml) and command-line tool makes this easy.

```bash
# Install js-yaml as a development only dependency in your extension
$ npm install js-yaml --save-dev

# Use the command-line tool to convert the yaml grammar to json
$ npx js-yaml syntaxes/abc.tmLanguage.yaml > syntaxes/abc.tmLanguage.json
```
