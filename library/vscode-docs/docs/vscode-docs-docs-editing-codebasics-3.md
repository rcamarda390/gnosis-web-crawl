---
title: "Basic editing: Save / Auto Save"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/codebasics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Basic editing: Save / Auto Save."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-4.md
---

# Basic editing

> Source: https://code.visualstudio.com/docs/editing/codebasics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Basic editing: Save / Auto Save.

## Save / Auto Save

By default, VS Code requires an explicit action to save your changes to disk, kb(workbench.action.files.save).

When an editor has unsaved changes, a dot indicator is displayed in the editor tab, and the Explorer view shows a badge indicating the number of unsaved files. These changes are not yet saved to disk, but VS Code automatically backs them up so they can be restored if the application closes unexpectedly (see Hot Exit).

However, it's easy to turn on Auto Save, which will save your changes after a configured delay or when focus leaves the editor. With this option turned on, there is no need to explicitly save the file. The easiest way to turn on Auto Save is with the File > Auto Save toggle that turns on and off save after a delay.

For more control over Auto Save, open User or Workspace [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) and find the associated settings:

* setting(files.autoSave): Can have the values:
  * off - to disable auto save.
  * afterDelay - to save files after a configured delay (default 1000 ms).
  * onFocusChange - to save files when focus moves out of the editor of the dirty file.
  * onWindowChange - to save files when the focus moves out of the VS Code window.
* setting(files.autoSaveDelay): Configures the delay in milliseconds when setting(files.autoSave) is configured to afterDelay. The default is 1000 ms.

If you want to customize the Auto Save functionality for specific languages or file types, you can do so from the settings.json file by adding language-specific rules.

For example, to disable Auto Save for LaTeX files:

```json
    "[latex]": {
        "files.autoSave": "off",
    },
```

## Hot Exit

By default, VS Code remembers unsaved changes to files when you exit. Hot exit is triggered when the application is closed via File > Exit (Code > Quit on macOS) or when the last window is closed.

You can configure hot exit by setting setting(files.hotExit) to the following values:

* "off": Disable hot exit.
* "onExit": Hot exit will be triggered when the application is closed, that is when the last window is closed on Windows/Linux or when the workbench.action.quit command is triggered (from the Command Palette, keyboard shortcut or menu). All windows without folders opened will be restored upon next launch.
* "onExitAndWindowClose": Hot exit will be triggered when the application is closed, that is when the last window is closed on Windows/Linux or when the workbench.action.quit command is triggered (from the Command Palette, keyboard shortcut or menu), and also for any window with a folder opened regardless of whether it is the last window. All windows without folders opened will be restored upon next launch. To restore folder windows as they were before shutdown, set setting(window.restoreWindows) to all.

If something goes wrong with hot exit, all backups are stored in the following folders for standard install locations:

* Windows %APPDATA%\Code\Backups
* macOS $HOME/Library/Application Support/Code/Backups
* Linux $HOME/.config/Code/Backups

## Find and replace

VS Code allows you to quickly find and replace text in the currently opened file. Press kb(actions.find) to open the Find control in the editor and type the search string. The search results are highlighted in the editor, overview ruler, and minimap.

VS Code immediately starts searching as you type. To only start searching when you press kbstyle(Enter), clear the setting(editor.find.findOnType) setting.

To automatically close the Find control after a match is found and return focus to the editor, enable the setting(editor.find.closeOnResult) setting.

If there are multiple matches in the current file, press kb(editor.action.nextMatchFindAction) to go to the next result or kb(editor.action.previousMatchFindAction) to go to the previous result while the find input box has focus.

By default, VS Code saves the history of your find and replace queries for a workspace and restores it across restarts. You can configure this behavior with the setting(editor.find.history) and setting(editor.find.replaceHistory) settings. Set the value to never to disable saving the history.
