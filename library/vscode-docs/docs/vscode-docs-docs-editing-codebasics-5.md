---
title: "Basic editing: Advanced search options"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/codebasics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Basic editing: Advanced search options."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-6.md
---

# Basic editing

> Source: https://code.visualstudio.com/docs/editing/codebasics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Basic editing: Advanced search options.

## Advanced search options

Advanced search options

In the two input boxes below the search box, you can enter patterns to include or exclude from the search. If you enter example, that will match every folder and file named example in the workspace. If you enter ./example, that will match the folder example/ at the top level of your workspace. Use , to separate multiple patterns. Paths must use forward slashes. You can also use [glob pattern](https://code.visualstudio.com/docs/editor/glob-patterns.md) syntax, for example:

* * to match zero or more characters in a path segment
* ? to match on one character in a path segment
* `` to match any number of path segments, including none
* {} to group conditions (for example {/*.html,/*.txt} matches all HTML and text files)
* [] to declare** a range of characters to match (example.[0-9] to match on example.0, example.1, …)
* [!...] to negate a range of characters to match (example.[!0-9] to match on example.a, example.b, but not example.0)

Note about case sensitivity: Glob patterns follow your operating system's file system rules. On Windows and macOS, patterns are case-insensitive (for example, *.CS matches file.cs). On Linux, patterns are case-sensitive. This is separate from the search text Match Case toggle, which controls whether the search text itself is case-sensitive. Learn more about [glob patterns](https://code.visualstudio.com/docs/editor/glob-patterns.md#case-sensitivity).

VS Code excludes some folders by default to reduce the number of search results that you are not interested in (for example: node_modules). Open [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) to change these rules under the setting(files.exclude) and setting(search.exclude) section.

To search selected files inside an excluded folder without showing them in the Explorer, add a ! exception to setting(search.exclude) in your [settings.json file](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). For example, this exception searches node_modules/@types despite the default node_modules exclusion:

## Advanced search options (cont. 1)

```json
{
  "search.exclude": {
    "!node_modules/@types": true
  }
}
```

Search inherits patterns from setting(files.exclude), and an exception in either setting can override an exclusion in the other. Exceptions also apply to file search in Quick Open and override .gitignore rules. They apply only to these settings, not to the files to exclude input box. For precedence rules and limitations, see [exclude exceptions](https://code.visualstudio.com/docs/editor/glob-patterns.md#exclude-exceptions).

Note that glob patterns in the Search view work differently than in settings such as setting(files.exclude) and setting(search.exclude). In the settings, you must use /example to match a folder named example in subfolder folder1/example in your workspace. In the Search view, the `` prefix is assumed. The glob patterns in these settings are always evaluated relative to the path of the workspace folder.

Also note the Use Exclude Settings and Ignore Files toggle button in the files to exclude box. The toggle determines whether to exclude files that are ignored by your .gitignore files and/or matched by your setting(files.exclude) and setting(search.exclude) settings.

In the files to include box, you can use the Search only in changed files toggle button to restrict search results to files that have uncommitted source control changes. This toggle is disabled when there's no repository or no changes to search.

> [!NOTE]
> Patterns in .gitignore files are matched case-insensitively on Windows and macOS, and case-sensitively on Linux. Learn more about [glob pattern case sensitivity](https://code.visualstudio.com/docs/editor/glob-patterns.md#case-sensitivity).

> [!TIP]
> From the Explorer, you can right-click on a folder and select Find in Folder to search inside a folder only.
