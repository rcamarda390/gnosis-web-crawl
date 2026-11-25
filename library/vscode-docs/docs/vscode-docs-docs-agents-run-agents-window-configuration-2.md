---
title: "Configure the Agents window: Configure the new-session experience"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure the Agents window: Configure the new-session experience."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration-3.md
---

# Configure the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure the Agents window: Configure the new-session experience.

## Configure the new-session experience

### Personalize the welcome heading (Experimental)

Enable setting(sessions.chat.experimental.welcomePhrases) to show a rotating welcome phrase above the new-session composer in the Agents window.

To personalize the heading, select the pencil icon (Customize Welcome Message...), and then choose one of the following options:

* Name: Set the name used in welcome phrases. Clear the name to use the first name from your GitHub profile when available, or omit the name when your profile doesn't include one. You can also set the name with setting(sessions.chat.experimental.welcomeName). The name syncs across devices.
* Phrases: Open setting(sessions.chat.experimental.welcomeMessages) to add custom phrases or replace the default phrases.

The following example adds two custom phrases to the default phrases:

```json
"sessions.chat.experimental.welcomeMessages": {
    "mode": "append",
    "phrases": ["Ready, {name}?", "Let's ship it"]
}
```

Set mode to append to use your phrases and the default phrases, or set it to replace to use only your phrases. Use {name} anywhere in a phrase to insert the configured or GitHub profile name. If no name is available, VS Code removes the placeholder and its adjoining separator.

To hide the heading, right-click it and select Hide Welcome Message. This action turns off setting(sessions.chat.experimental.welcomePhrases). Re-enable the setting to show the heading again.

When screen reader optimized mode is active, the heading is announced once when the composer appears. Turn off setting(accessibility.verbosity.newSessionWelcome) to omit the announcement.

### Focus the workspace and harness pickers

With the unified workspace picker enabled, use kb(sessions.focusNewSessionWorkspacePicker) to focus the workspace picker or kb(sessions.focusNewSessionHarnessPicker) to focus the harness picker. To assign a keybinding, use the Configure Keybinding action in the picker's context menu.

## Adjust the window layout

### Arrange chat tabs and groups

For sessions that support [multiple chats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md), use setting(sessions.showChatTabs) to choose how conversations appear:

* Multiple: Show each open chat as a tab, with optional split groups.
* Single: Show the active chat as the session view. Selecting a nested session replaces the unpinned chat pane. A chat explicitly opened to the side stays visible, and closing the last nested session pane doesn't reopen the main chat.

In Multiple, arrange chat groups with the mouse or keyboard:

* Drag a tab to the center of another group to move it there.
* Drag a tab to a group's left, right, top, or bottom edge to create a group in that direction.
* Run Sessions: Split Chat Group Right, Sessions: Split Chat Group Down, Sessions: Move Chat to Previous Group, or Sessions: Move Chat to Next Group from the Command Palette (kb(workbench.action.showCommands)).
* Press kb(sessions.focusPreviousChatGroup) or kb(sessions.focusNextChatGroup) to move focus between groups.

Moving or closing the last chat in a group closes that group and expands the remaining groups. Visible and hidden chats, their history, group assignments, active chats, and split sizes are restored when you switch sessions or reload the window.

To arrange separate top-level sessions instead, see [Arrange sessions in a grid](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

To hide the sessions sidebar, select Toggle Sidebar in the top-left corner or press kb(workbench.action.toggleSidebarVisibility).

## View and edit Markdown files

feature(markdown-editor)

The Agents window supports Markdown Preview and the Markdown Editor for .md files. Which editor opens by default depends on setting(workbench.editor.markdownDefaultEditorInAgentsWindow).

* When enabled, .md files open with Markdown Editor.
* When disabled, .md files open with Markdown Preview.

This setting changes the default only in the Agents window. Learn how to open and use the editor in any window in [Markdown Editor](by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown.md).
