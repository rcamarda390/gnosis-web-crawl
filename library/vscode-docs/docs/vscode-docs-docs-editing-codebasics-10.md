---
title: "Basic editing: Indentation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/codebasics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Basic editing: Indentation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-11.md
---

# Basic editing

> Source: https://code.visualstudio.com/docs/editing/codebasics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Basic editing: Indentation.

## Indentation

VS Code lets you control text indentation and whether you'd like to use spaces or tab stops. By default, VS Code inserts spaces and uses 4 spaces per kbstyle(Tab) key. If you'd like to use another default, you can modify the setting(editor.insertSpaces) and setting(editor.tabSize) [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

```json
    "editor.insertSpaces": true,
    "editor.tabSize": 4,
```

### Auto-detection

VS Code analyzes your open file and determines the indentation used in the document. The auto-detected indentation overrides your default indentation settings. The detected setting is displayed on the right side of the Status Bar:

auto detect indentation

You can click on the Status Bar indentation display to bring up a dropdown with indentation commands allowing you to change the default settings for the open file or convert between tab stops and spaces.

indentation commands

> [!NOTE]
> VS Code auto-detection checks for indentations of 2, 4, 6 or 8 spaces. If your file uses a different number of spaces, the indentation may not be correctly detected. For example, if your convention is to indent with 3 spaces, you may want to turn off setting(editor.detectIndentation) and explicitly set the tab size to 3.

```json
    "editor.detectIndentation": false,
    "editor.tabSize": 3,
```

## File encoding support

Set the file encoding globally or per workspace by using the setting(files.encoding) setting in User Settings or Workspace Settings.

files.encoding setting

You can view the file encoding in the status bar.

Encoding in status bar

Click on the encoding button in the status bar to reopen or save the active file with a different encoding.

Reopen or save with a different encoding

Then choose an encoding.

Select an encoding

## Overtype mode

Prior to release 1.96, VS Code only supported *insert* mode, where characters are inserted at the cursor position, unless you installed the Vim [keymap extension](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md).

As of release 1.96, VS Code supports *overtype* mode, which lets you overwrite existing characters instead of inserting characters at the cursor position. By default, overtype mode is off.

To switch between insert and overtype mode, run the Toggle Overtype/Insert Mode command in the Command Palette or press (kb(editor.action.toggleOvertypeInsertMode)). When you're in overtype mode, a Status Bar indicator shows OVR.

You can change the cursor style for overtype mode by configuring the setting(editor.overtypeCursorStyle) setting.

Use the setting(editor.overtypeOnPaste) setting to overwrite text when pasting. You need to be in overtype mode for this setting to take effect.

## Compare files

VS Code supports several ways to compare the content of the current file or of any two files.

When you have an active file open in the editor, you have the following compare options:

* Compare with a workspace file: in the Command Palette, select File: Compare Active File With..., and then choose another file to compare with.
* Compare with clipboard: in the Command Palette, select File: Compare Active File with Clipboard (kb(workbench.files.action.compareWithClipboard)) to compare the current file with the clipboard content.
* Compare with saved: in the Command Palette, select File: Compare Active File with Saved (kb(workbench.files.action.compareWithSaved)) to compare the current file with the last saved version.

To compare any two files:

* Right-click on a file in the Explorer view and select Select for Compare. Then, right-click on a second file and select Compare with Selected.
* To start a comparison between two empty editor windows, select File: Compare New Untitled Text Files from the Command Palette.

> [!TIP]
> You can start VS Code from the command line with the --diff option to compare two files. Learn more about the [VS Code command line interface](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md).
