---
title: "User interface: Explorer view"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User interface: Explorer view."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-5.md
---

# User interface

> Source: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User interface: Explorer view.

## Explorer view

The Explorer view is used to browse, open, and manage the files and folders in your project. VS Code is file and folder based and you can get started immediately by opening a file or folder in VS Code.

After you open a folder in VS Code, the contents of the folder are shown in the Explorer view. You can do many things from here:

* Create, delete, and rename files and folders.
* Move files and folders with drag and drop.
* Use the context menu to explore all options.

> [!TIP]
> You can drag and drop files into the Explorer view from outside VS Code to copy them. If the explorer is empty, VS Code opens the files instead. You can also copy-paste files from outside VS Code into the Explorer view. With the setting(explorer.autoOpenDroppedFile) setting, you to configure whether to automatically open the file or not.

VS Code works well with other tools that you might use, especially command-line tools. If you want to run a command-line tool in the context of the folder you currently have open in VS Code, right-click the folder and select Open in Integrated Terminal.

You can also navigate to the location of a file or folder in the native operating system file explorer by right-clicking on a file or folder and selecting Reveal in File Explorer on Windows, Reveal in Finder on macOS, or Open Containing Folder on Linux.

> [!TIP]
> Type kb(workbench.action.quickOpen) (Quick Open) to quickly search and open a file by its name.

By default, VS Code excludes some folders from showing in the Explorer view, such as .git. Use the setting(files.exclude) setting to configure rules for hiding files and folders from the Explorer view. Glob patterns in this setting follow your operating system's case sensitivity rules (case-insensitive on Windows/macOS, case-sensitive on Linux). Learn more about [glob patterns](https://code.visualstudio.com/docs/editor/glob-patterns.md).

## Explorer view (cont. 1)

You can also hide files and folders that are specified in your .gitignore files by enabling the setting(explorer.excludeGitIgnore) setting. When enabled, .gitignore patterns are applied with case-insensitive matching on Windows and macOS, and case-sensitive matching on Linux. For example, a pattern like node_modules in your .gitignore will match node_modules/, Node_Modules/, NODE_MODULES/, and other case variations on Windows and macOS, but only exact matches on Linux.

To show selected files or folders inside an excluded folder, add a ! exception to setting(files.exclude) in your [settings.json file](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). For example, hide node_modules but keep node_modules/@types visible:

```json
{
  "files.exclude": {
    "node_modules": true,
    "!node_modules/@types": true
  }
}
```

The Explorer shows @types and its contents, along with the parent node_modules folder, while other entries in node_modules stay hidden. Exceptions also override .gitignore exclusions. Learn more about [exclude exceptions and their limitations](https://code.visualstudio.com/docs/editor/glob-patterns.md#exclude-exceptions).

When setting(imageCarousel.explorerContextMenu.enabled) _(Experimental)_ is enabled, you can right-click image or video files or folders in the Explorer and select Open Images in Carousel to browse media files in a dedicated carousel view. This also works with multi-selection.

> [!TIP]
> You can hide derived resources files, like *.meta in Unity, or *.js in a TypeScript project. For Unity to exclude the *.cs.meta files, the pattern to choose would be: "/*.cs.meta": true. For TypeScript, you can exclude generated JavaScript for TypeScript files with: "/*.js": {"when": "$(basename).ts"}.
