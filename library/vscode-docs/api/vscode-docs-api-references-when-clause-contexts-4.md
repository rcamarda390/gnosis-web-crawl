---
title: "when clause contexts: Available context keys (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/when-clause-contexts.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use when clause contexts: Available context keys (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts-5.md
---

# when clause contexts

> Source: https://code.visualstudio.com/api/references/when-clause-contexts.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use when clause contexts: Available context keys (cont. 3).

## Available context keys (cont. 3)

inlineSuggestionHasIndentation | True when the inline suggestion starts with whitespace indentation.
renameInputVisible | Rename input text box is visible.
referenceSearchVisible | Peek References peek window is open.
inReferenceSearchEditor | The Peek References peek window editor has focus.
config.editor.stablePeek | Keep peek editors open (controlled by editor.stablePeek setting).
codeActionMenuVisible | Code Action menu is visible.
parameterHintsVisible | Parameter hints are visible (controlled by editor.parameterHints.enabled setting).
parameterHintsMultipleSignatures | Multiple parameter hints are displayed.
Debugger contexts |
debuggersAvailable | An appropriate debugger extension is available.
inDebugMode | A debug session is running.
debugState | Active debugger state.<br>Possible values are inactive, initializing, stopped, running.
debugType | True when debug type matches.<br>Example: "debugType == 'node'".
inDebugRepl | Focus is in the Debug Console REPL.
Integrated terminal contexts |
terminalFocus | An integrated terminal has focus.
terminalIsOpen | An integrated terminal is opened.
Task execution contexts |
shellExecutionSupported | True when VS Code can run ShellExecution tasks.
processExecutionSupported | True when VS Code can run ProcessExecution tasks.
customExecutionSupported | True when VS Code can run CustomExecution tasks.
Timeline view contexts |
timelineFollowActiveEditor | True if the Timeline view is following the active editor.
timelineForWorkspace | True when the Timeline view shows the whole workspace's history rather than a file or folder timeline. See [Workspace timeline providers](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline.md).
Timeline view item contexts |
timelineItem | The item's TimelineItem.contextValue, used to target [Timeline item actions](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline.md).<br>Example: "timelineItem == saveHistoryEntry".
Extension contexts |

## Available context keys (cont. 4)

extension | True when the extension's ID matches.<br>Example: "extension == eamodio.gitlens".
extensionStatus | True when the extension is installed.<br>Example: "extensionStatus == installed".
extensionHasConfiguration | True if the extension has configuration.
Testing contexts |
testId | True when the current Testing item ID matches.
controllerId | True when the current Testing controller ID matches.
testing.testItemHasUri | True when the current Testing item is associated with a URI.
Workspace contexts |
virtualWorkspace | True when the current workspace uses a virtual file system.
isWorkspaceTrusted | True when the current workspace is trusted.
Global UI contexts |
notificationFocus | Notification has keyboard focus.
notificationCenterVisible | Notification Center is visible at the bottom right of VS Code.
notificationToastsVisible | Notification toast is visible at the bottom right of VS Code.
searchViewletVisible | Search view is open.
sideBarVisible | Side Bar is displayed.
sideBarFocus | Side Bar has focus.
panelFocus | Panel has focus.
inZenMode | Window is in Zen Mode.
isCenteredLayout | Editor is in centered layout mode.
workbenchState | Can be empty, folder (1 folder), or workspace.
workspaceFolderCount | Count of workspace folders.
replaceActive | Search view Replace text box is open.
view | For view/title and view/item/context, the view to display the command in.<br>Example: "view == myViewsExplorerID".
viewItem | For view/item/context, the contextValue from the tree item.<br>Example:  "viewItem == someContextValue".
webviewId | For webview/context, the webview ID to display the command in.<br>Example: "webviewId == catCoding".
webviewSection | For webview/context, the section of the webview to display the command in.<br>Example: "webviewSection == 'editor'".
isFullscreen | True when window is in fullscreen.
focusedView | The identifier of the currently focused view.
canNavigateBack | True if it is possible to navigate back.
