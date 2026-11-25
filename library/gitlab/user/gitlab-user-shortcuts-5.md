---
title: "GitLab keyboard shortcuts: Rich text editor (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/shortcuts
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab keyboard shortcuts: Rich text editor (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-shortcuts.md
  - by-subject/gitlab/user/gitlab-user-shortcuts-4.md
  - by-subject/gitlab/user/gitlab-user-shortcuts-6.md
---

# GitLab keyboard shortcuts

> Source: https://docs.gitlab.com/user/shortcuts · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab keyboard shortcuts: Rich text editor (cont. 2).

## Rich text editor (cont. 2)

| macOS shortcut | Windows/Linux shortcut | Description |
|----------------|------------------------|-------------|
| <kbd>Command</kbd>+<kbd>,</kbd> | <kbd>Control</kbd>+<kbd>,</kbd> | Subscript |
| <kbd>Command</kbd>+<kbd>.</kbd> | <kbd>Control</kbd>+<kbd>.</kbd> | Superscript |
| <kbd>Tab</kbd> | <kbd>Tab</kbd> | Indent list |
| <kbd>Shift</kbd>+<kbd>Tab</kbd> | <kbd>Shift</kbd>+<kbd>Tab</kbd> | Outdent list |

#### Text selection

| macOS shortcut                    | Windows shortcut                  | Description |
|-----------------------------------|-----------------------------------|-------------|
| <kbd>Command</kbd>+<kbd>a</kbd>   | <kbd>Control</kbd>+<kbd>a</kbd>   | Select all |
| <kbd>Shift</kbd>+<kbd>←</kbd>     | <kbd>Shift</kbd>+<kbd>←</kbd>     | Extend selection one character to left |
| <kbd>Shift</kbd>+<kbd>→</kbd>     | <kbd>Shift</kbd>+<kbd>→</kbd>     | Extend selection one character to right |
| <kbd>Shift</kbd>+<kbd>↑</kbd>     | <kbd>Shift</kbd>+<kbd>↑</kbd>     | Extend selection one line up |
| <kbd>Shift</kbd>+<kbd>↓</kbd>     | <kbd>Shift</kbd>+<kbd>↓</kbd>     | Extend selection one line down |
| <kbd>Command</kbd>+<kbd>Shift</kbd>+<kbd>↑</kbd> | <kbd>Control</kbd>+<kbd>Shift</kbd>+<kbd>↑</kbd> | Extend selection to the beginning of the document |
| <kbd>Command</kbd>+<kbd>Shift</kbd>+<kbd>↓</kbd> | <kbd>Control</kbd>+<kbd>Shift</kbd>+<kbd>↓</kbd> | Extend selection to the end of the document |

## GitLab Duo Chat

- Tier: Premium, Ultimate
- Add-on: GitLab Duo Core, Pro, or Enterprise, GitLab Duo with Amazon Q
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- Introduced in GitLab 18.7.

The following shortcuts are available when using [GitLab Duo Non-Agentic Chat](by-subject/gitlab/user/gitlab-user-gitlab-duo-chat.md) with a supported IDE.

| macOS shortcut                    | Windows shortcut                  | Description | VS Code | JetBrains IDEs | Visual Studio |
|-----------------------------------|-----------------------------------|-------------|---|---|---|
| <kbd>Option</kbd>+<kbd>d</kbd> | <kbd>Alt</kbd>+<kbd>d</kbd> | Open or close Chat, or switch focus to Chat if already open| Yes | Yes | No |
| <kbd>Option</kbd>+<kbd>n</kbd> | <kbd>Alt</kbd>+<kbd>n</kbd> | In Chat, start a new conversation. | Yes | No | No |
| <kbd>Option</kbd>+<kbd>r</kbd> | <kbd>Alt</kbd>+<kbd>r</kbd> | [Refactor code](https://docs.gitlab.com/user/gitlab_duo_chat/examples.md#refactor-code-in-the-ide)| Yes | No | No |
| <kbd>Option</kbd>+<kbd>t</kbd> | <kbd>Alt</kbd>+<kbd>t</kbd> | [Write tests](https://docs.gitlab.com/user/gitlab_duo_chat/examples.md#write-tests-in-the-ide)| Yes | No | No |

You can customize these shortcuts in your IDE.

#### Customize in VS Code

1. In VS Code, go to Settings > Keyboard Shortcuts.
1. In the search text box, enter <kbd>GitLab</kbd> to find all GitLab shortcuts.
1. For the shortcut you want to customize, select Change Keybinding (Enter).
1. Press the new shortcut key combination, and press <kbd>Enter</kbd>.

#### Customize in JetBrains IDEs

1. In your JetBrains IDE, go to Settings > Keymap, or the equivalent keyboard
   mapping settings for your IDE.
1. Find all GitLab shortcuts.
1. Customize the appropriate shortcut and save.

#### Customize in Visual Studio

## GitLab Duo Chat (cont. 1)

1. In Visual Studio, go to Tools > Options.
1. Go to Environment > Keyboard.
1. In the Show commands containing: text box, enter <kbd>GitLab</kbd> to find all GitLab shortcuts.
1. Under Press shortcut keys, select the current shortcut key combination.
1. Press the new shortcut key combination, and select Assign.
1. Select OK.

## Epics

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

These shortcuts are available when viewing [epics](https://docs.gitlab.com/user/group/epics/_index.md):

| Keyboard shortcut            | Description       |
|------------------------------|-------------------|
| <kbd>e</kbd>                 | Edit description. |
| <kbd>l</kbd>                 | Change label.     |
| <kbd>c</kbd>+<kbd>r</kbd>    | Copy epic reference. |
