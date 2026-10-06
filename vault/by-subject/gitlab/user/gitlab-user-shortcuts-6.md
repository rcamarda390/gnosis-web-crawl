---
title: "GitLab keyboard shortcuts: GitLab Duo Chat"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/shortcuts
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab keyboard shortcuts: GitLab Duo Chat."
relates_to: ["gitlab-user-shortcuts", "gitlab-user-shortcuts-5"]
---

# GitLab keyboard shortcuts

> Source: https://docs.gitlab.com/user/shortcuts · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab keyboard shortcuts: GitLab Duo Chat.

## GitLab Duo Chat

{{< details >}}

- Tier: Premium, Ultimate
- Add-on: GitLab Duo Core, Pro, or Enterprise, GitLab Duo with Amazon Q
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- Introduced in GitLab 18.7.

{{< /history >}}

The following shortcuts are available when using [GitLab Duo Non-Agentic Chat](gitlab_duo_chat/_index.md) with a supported IDE.

| macOS shortcut                    | Windows shortcut                  | Description | VS Code | JetBrains IDEs | Visual Studio |
|-----------------------------------|-----------------------------------|-------------|---|---|---|
| <kbd>Option</kbd>+<kbd>d</kbd>    | <kbd>Alt</kbd>+<kbd>d</kbd> | Open or close Chat, or switch focus to Chat if already open| {{< yes >}} | {{< yes >}} | {{< no >}} |
| <kbd>Option</kbd>+<kbd>n</kbd>    | <kbd>Alt</kbd>+<kbd>n</kbd> | In Chat, start a new conversation. | {{< yes >}} | {{< no >}} | {{< no >}} |
| <kbd>Option</kbd>+<kbd>r</kbd>    | <kbd>Alt</kbd>+<kbd>r</kbd> | [Refactor code](gitlab_duo_chat/examples.md#refactor-code-in-the-ide)| {{< yes >}} | {{< no >}} | {{< no >}} |
| <kbd>Option</kbd>+<kbd>t</kbd>    | <kbd>Alt</kbd>+<kbd>t</kbd> | [Write tests](gitlab_duo_chat/examples.md#write-tests-in-the-ide)| {{< yes >}} | {{< no >}} | {{< no >}} |

You can customize these shortcuts in your IDE.

#### Customize in VS Code

1. In VS Code, go to **Settings** > **Keyboard Shortcuts**.
1. In the search text box, enter <kbd>GitLab</kbd> to find all GitLab shortcuts.
1. For the shortcut you want to customize, select **Change Keybinding (Enter)** {{< icon name="pencil" >}}.
1. Press the new shortcut key combination, and press <kbd>Enter</kbd>.

#### Customize in JetBrains IDEs

1. In your JetBrains IDE, go to **Settings** > **Keymap**, or the equivalent keyboard
   mapping settings for your IDE.
1. Find all GitLab shortcuts.
1. Customize the appropriate shortcut and save.

#### Customize in Visual Studio

## GitLab Duo Chat (cont. 1)

1. In Visual Studio, go to **Tools** > **Options**.
1. Go to **Environment** > **Keyboard**.
1. In the **Show commands containing:** text box, enter <kbd>GitLab</kbd> to find all GitLab shortcuts.
1. Under **Press shortcut keys**, select the current shortcut key combination.
1. Press the new shortcut key combination, and select **Assign**.
1. Select **OK**.

## Epics

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

These shortcuts are available when viewing [epics](group/epics/_index.md):

| Keyboard shortcut            | Description       |
|------------------------------|-------------------|
| <kbd>e</kbd>                 | Edit description. |
| <kbd>l</kbd>                 | Change label.     |
| <kbd>c</kbd>+<kbd>r</kbd>    | Copy epic reference. |

## Disable keyboard shortcuts

To disable keyboard shortcuts:

1. In the upper-right corner, select your avatar.
1. Select **Preferences**.
1. In the **Behavior** section, clear the **Enable keyboard shortcuts** checkbox.
1. Select **Save changes**.

## Enable keyboard shortcuts

To enable keyboard shortcuts:

1. In the upper-right corner, select your avatar.
1. Select **Preferences**.
1. In the **Behavior** section, select the **Enable keyboard shortcuts** checkbox.
1. Select **Save changes**.

## Troubleshooting

### Linux shortcuts

Linux users may encounter GitLab keyboard shortcuts that are overridden by
their operating system, or their browser.
