---
title: "GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in the Web IDE"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in the Web IDE."
relates_to: ["gitlab-user-gitlab-duo-chat", "gitlab-user-gitlab-duo-chat-2", "gitlab-user-gitlab-duo-chat-4"]
---

# GitLab Duo Non-Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in the Web IDE.

## Use GitLab Duo Chat in the Web IDE

To use GitLab Duo Chat in the Web IDE on GitLab:

1. Open the Web IDE:
   1. In the GitLab UI, in the top bar, select **Search or go to** and find your project.
   1. Select a file. Then in the upper right, select **Edit** > **Open in Web IDE**.
1. Open Chat by using one of the following methods:
   - In the left sidebar, select **GitLab Duo Chat**.
   - In the file that you have open in the editor, select some code.
     1. Right-click and select **GitLab Duo Chat**.
     1. Select **Explain selected snippet**, **Fix**, **Generate tests**, **Open Quick Chat**, or **Refactor**.
   - Use the keyboard shortcut:
     - On Windows or Linux: <kbd>ALT</kbd>+<kbd>d</kbd>
     - On macOS: <kbd>Option</kbd>+<kbd>d</kbd>
1. In the message box, enter your question and press <kbd>Enter</kbd> or select **Send**.

If you have selected code in the editor, this selection is included with your question to GitLab Duo Chat.
For example, you can select code and ask Chat, `Can you simplify this?`.

### Check configuration diagnostics

To check your GitLab Duo configuration diagnostics and system settings, including
system versioning, feature state management, and feature flags:

- In the Chat pane, in the upper-right corner, select **Status**.

## Use GitLab Duo Chat in VS Code

{{< history >}}

- Status [added](https://gitlab.com/gitlab-org/gitlab-vscode-extension/-/issues/1712) in the GitLab for VS Code extension 5.29.0.

{{< /history >}}

Prerequisites:

- You've [installed and configured the VS Code extension](../../editor_extensions/visual_studio_code/setup.md).

To use GitLab Duo Chat in the GitLab for VS Code extension:

1. In VS Code, open a file. The file does not need to be a file in a Git repository.
1. In the left sidebar, select **GitLab Duo Chat** ({{< icon name="duo-chat" >}}).
1. In the message box, enter your question and press <kbd>Enter</kbd> or select **Send**.

If you have selected code in the editor, this selection is included with your question to GitLab Duo Chat.
For example, you can select code and ask Chat, `Can you simplify this?`.

## Use Chat while working in the editor window

{{< history >}}

- Introduced as [generally available](https://gitlab.com/groups/gitlab-org/-/work_items/15218) in the GitLab for VS Code extension 5.15.0.
- Insert Snippet [added](https://gitlab.com/gitlab-org/gitlab-vscode-extension/-/merge_requests/2150) in the GitLab for VS Code extension 5.25.0.

{{< /history >}}

To open GitLab Duo Chat in the editor window, use any of these methods:

- From a keyboard shortcut:
  - On Windows and Linux: <kbd>ALT</kbd>+<kbd>c</kbd>
  - On macOS: <kbd>Option</kbd>+<kbd>c</kbd>
- In the currently open file in your IDE, right-click and select **GitLab Duo Chat** > **Open Quick Chat**.
  Select some code to provide additional context.
- Open the Command Palette, then select **GitLab Duo Chat: Open Quick Chat**.

After Quick Chat opens:

1. In the message box, enter your question. You can also:
   - Type `/` to display all available commands.
   - Type `/re` to display `/refactor` and `/reset`.
1. To send your question, select **Send**, or press <kbd>Command</kbd>+<kbd>Enter</kbd>.
1. To interact with the responses, above the code blocks, use the **Copy Snippet** and **Insert Snippet** links.
1. To exit chat, select the chat icon in the gutter, or press **Escape** while focused on the chat.

## Check the status of Chat

To check the health of your GitLab Duo configuration:

- In the chat pane, in the upper-right corner, select **Status**.

## Close Chat

To close GitLab Duo Chat:

- For GitLab Duo Chat in the left sidebar, select **GitLab Duo Chat** ({{< icon name="duo-chat" >}}).
- For the quick chat window that's embedded in your file, in the upper-right corner,
  select **Collapse** ({{< icon name="chevron-lg-up" >}}).
