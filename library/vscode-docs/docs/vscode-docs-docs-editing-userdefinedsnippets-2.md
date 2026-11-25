---
title: "Snippets in Visual Studio Code: File template snippets"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/userdefinedsnippets.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Snippets in Visual Studio Code: File template snippets."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets-3.md
---

# Snippets in Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/userdefinedsnippets.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Snippets in Visual Studio Code: File template snippets.

## File template snippets

You can add the isFileTemplate attribute to your snippet's definition if the snippet is intended to populate or replace a file's contents. File template snippets are displayed in a dropdown when you run the Snippets: Fill File with Snippet command in a new or existing file.

## Snippet scope

Snippets are scoped so that only relevant snippets are suggested. Snippets can be scoped by either:

1. the language(s) to which snippets are scoped (possibly all)
2. the project(s) to which snippets are scoped (probably all)

## Language snippet scope

Every snippet is scoped to one, several, or all ("global") languages based on whether it is defined in:

1. a language snippet file
2. a global snippet file

Single-language user-defined snippets are defined in a specific language's snippet file (for example javascript.json), which you can access by language identifier through Snippets: Configure Snippets. A snippet is only accessible when editing the language for which it is defined.

Multi-language and global user-defined snippets are all defined in "global" snippet files (JSON with the file suffix .code-snippets), which is also accessible through Snippets: Configure Snippets. In a global snippets file, a snippet definition may have an additional scope property that takes one or more [language identifiers](https://code.visualstudio.com/docs/languages/identifiers.md), which makes the snippet available only for those specified languages. If no scope property is given, then the global snippet is available in all languages.

Most user-defined snippets are scoped to a single language, and so are defined in a language-specific snippet file.

## Project snippet scope

You can also have a global snippets file (JSON with file suffix .code-snippets) scoped to your project. Project-folder snippets are created with the New Snippets file for '\<folder-name\>'... option in the Snippets: Configure Snippets dropdown menu and are located at the root of the project in a .vscode folder. Project snippet files are useful for sharing snippets with all users working in that project. Project-folder snippets are similar to global snippets and can be scoped to specific languages through the scope property.

## File pattern scope

You can further control when snippets appear by using the optional include and exclude properties to specify file patterns. These properties work with both language-specific and global snippet files, and can be combined with the scope property for more precise control over snippet suggestions.

* include - A glob pattern or array of glob patterns that specifies which files the snippet should appear in.
* exclude - A glob pattern or array of glob patterns that specifies which files the snippet should not appear in.

Pattern matching works as follows:

* Filename-only patterns (for example, *.test.ts) match based on the filename, regardless of the file's location in your project.
* Path-based patterns (for example, /*.test.ts or /dist/**) match against the full file path.
* If a file matches both include and exclude patterns, the exclude pattern takes precedence.
* If neither property is specified, the snippet appears in all applicable files based on the scope property.

<details>
<summary>Examples</summary>

Example: Test snippets

This snippet only appears in TypeScript test files:

```json
{
  "Test Block": {
    "prefix": "test",
    "body": [
      "test('${1:description}', () => {",
      "\t${0}",
      "});"
    ],
    "description": "Insert a test block",
    "scope": "typescript",
    "include": ["**/*.test.ts", "**/*.spec.ts"]
  }
}
```

Example: Excluding directories

This snippet appears in all JavaScript files except those in dist or node_modules directories:

```json
{
  "Console Log": {
    "prefix": "log",
    "body": "console.log(${0});",
    "description": "Insert console.log",
    "scope": "javascript",
    "exclude": ["**/dist/**", "**/node_modules/**"]
  }
}
```

Example: Configuration file snippet

This snippet only appears in travis.yml files, using a filename-only pattern:
