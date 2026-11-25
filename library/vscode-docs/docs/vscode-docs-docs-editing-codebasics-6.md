---
title: "Basic editing: Troubleshoot search performance and excessive ripgrep processes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/codebasics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Basic editing: Troubleshoot search performance and excessive ripgrep processes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-7.md
---

# Basic editing

> Source: https://code.visualstudio.com/docs/editing/codebasics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Basic editing: Troubleshoot search performance and excessive ripgrep processes.

## Troubleshoot search performance and excessive ripgrep processes

VS Code uses the [ripgrep](https://github.com/BurntSushi/ripgrep) (rg) tool to perform fast workspace searches. In large codebases, if search becomes slow or if multiple rg processes consume high CPU, verify the following configuration:

1. Check the Use Exclude Settings and Ignore Files toggle: In the Search view, expand Toggle Search Details (the ellipsis ... icon) and confirm that the Use Exclude Settings and Ignore Files toggle button (the gear icon) in the files to exclude box is enabled.
   Turning off this toggle bypasses ignore files and the files.exclude and search.exclude settings. This can include large directories such as node_modules and build output, increasing search time and CPU usage. Explicit patterns in files to include and files to exclude still apply.
2. Verify ignore settings: Confirm that setting(search.useIgnoreFiles) is set to true (the default) in your settings so that .gitignore and .ignore files are respected during searches.
3. Disable symbolic link following: If your workspace contains cyclic or large symlinked directories, set setting(search.followSymlinks) to false in your settings to prevent rg from traversing external or recursive links.
4. Exclude large generated directories: Add project-specific build folders, package manager artifacts, or worktrees to setting(search.exclude) in your settings.json:

   ```json
   {
     "search.exclude": {
       "**/node_modules/**": true,
       "**/target/**": true,
       "**/.worktrees/**": true
     }
   }
   ```

> [!TIP]
> For additional troubleshooting when search results are missing or take longer than expected, consult the [Search Issues wiki](https://github.com/microsoft/vscode/wiki/Search-Issues).

## Search and replace

You can also Search and Replace across files. Expand the Search widget to display the Replace text box.

search and replace

When you type text into the Replace text box, you will see a diff display of the pending changes. You can replace across all files from the Replace text box, replace all in one file or replace a single change.

search and replace diff view

> [!TIP]
> You can quickly reuse a previous search term by using kb(history.showNext) and kb(history.showPrevious) to navigate through your search term history.

## Case changing in regex replace

VS Code supports changing the case of regex matching groups while doing Search and Replace in the editor or globally. This is done with the modifiers \u\U\l\L, where \u and \l will upper/lowercase a single character, and \U and \L will upper/lowercase the rest of the matching group.

Example:

<video src="images/codebasics/case-change-replace.mp4" title="Video showing Changing case while doing find and replace." autoplay loop controls muted></video>

The modifiers can also be stacked - for example, \u\u\u$1 will uppercase the first three characters of the group, or \l\U$1 will lowercase the first character, and uppercase the rest. The capture group is referenced by $n in the replacement string, where n is the order of the capture group.
