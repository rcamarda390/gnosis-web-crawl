---
title: "Built-in Commands: Commands (cont. 9)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/commands.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Built-in Commands: Commands (cont. 9)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-commands-5.md
---

# Built-in Commands

> Source: https://code.visualstudio.com/api/references/commands.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Commands: Commands (cont. 9).

## Commands (cont. 9)

vscode.openFolder - Open a folder or workspace in the current window or new window depending on the newWindow argument. Note that opening in the same window will shut down the current extension host process and start a new one on the given folder/workspace unless the newWindow parameter is set to true.

* _uri_ - (optional) Uri of the folder or workspace file to open. If not provided, a native dialog will ask the user for the folder
* _options_ - (optional) Options. Object with the following properties: forceNewWindow: Whether to open the folder/workspace in a new window or the same. Defaults to opening in the same window. forceReuseWindow: Whether to force opening the folder/workspace in the same window.  Defaults to false. noRecentEntry: Whether the opened URI will appear in the 'Open Recent' list. Defaults to false. Note, for backward compatibility, options can also be of type boolean, representing the forceNewWindow setting.

vscode.newWindow - Opens a new window depending on the newWindow argument.

* _options_ - (optional) Options. Object with the following properties: reuseWindow: Whether to open a new window or the same. Defaults to opening in a new window.

vscode.removeFromRecentlyOpened - Removes an entry with the given path from the recently opened list.

* _path_ - URI or URI string to remove from recently opened.

moveActiveEditor - Move the active editor by tabs or groups

* _Active editor move argument_ - Argument Properties:
  * 'to': String value providing where to move.
  * 'by': String value providing the unit for move (by tab or by group).
  * 'value': Number value providing how many positions or an absolute position to move.

copyActiveEditor - Copy the active editor by groups

* _Active editor copy argument_ - Argument Properties:
  * 'to': String value providing where to copy.
  * 'value': Number value providing how many positions or an absolute position to copy.

vscode.getEditorLayout - Get Editor Layout

## Commands (cont. 10)

* _(returns)_ - An editor layout object, in the same format as vscode.setEditorLayout

workbench.action.files.newUntitledFile - New Untitled Text File

* _New Untitled Text File arguments_ - The editor view type or language ID if known

workbench.extensions.installExtension - Install the given extension

* _extensionIdOrVSIXUri_ - Extension id or VSIX resource uri
* _options_ - (optional) Options for installing the extension. Object with the following properties: installOnlyNewlyAddedFromExtensionPackVSIX: When enabled, VS Code installs only newly added extensions from the extension pack VSIX. This option is considered only when installing VSIX.

workbench.extensions.uninstallExtension - Uninstall the given extension

* _ID of the extension to uninstall_ -

workbench.extensions.search - Search for a specific extension

* _Query to use in search_ -

workbench.action.tasks.runTask - Run Task

* _args_ - Filters the tasks shown in the Quick Pick

workbench.action.openIssueReporter - Open the issue reporter and optionally prefill part of the form.

* _options_ - Data to use to prefill the issue reporter with.

vscode.openIssueReporter - Open the issue reporter and optionally prefill part of the form.

* _options_ - Data to use to prefill the issue reporter with.

workbench.action.openLogFile - workbench.action.openLogFile

* _logFile_ -

workbench.action.openWalkthrough - Open the walkthrough.

* _walkthroughID_ - ID of the walkthrough to open.
* _toSide_ - Opens the walkthrough in a new editor group to the side.

## Simple commands

Simple commands that do not require parameters can be found in the Keyboard Shortcuts list in the default keybindings.json file. The unbound commands are listed in a comment block at the bottom of the file.

To review the default keybindings.json, run Preferences: Open Default Keyboard Shortcuts (JSON) from the Command Palette (kb(workbench.action.showCommands)).
