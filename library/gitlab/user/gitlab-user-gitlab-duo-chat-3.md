---
title: "GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in the Web IDE"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in the Web IDE."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-2.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-4.md
---

# GitLab Duo Non-Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in the Web IDE.

## Use GitLab Duo Chat in the Web IDE

To use GitLab Duo Chat in the Web IDE on GitLab:

1. Open the Web IDE:
   1. In the GitLab UI, in the top bar, select Search or go to and find your project.
   1. Select a file. Then in the upper right, select Edit > Open in Web IDE.
1. Open Chat by using one of the following methods:
   - In the left sidebar, select GitLab Duo Chat.
   - In the file that you have open in the editor, select some code.
     1. Right-click and select GitLab Duo Chat.
     1. Select Explain selected snippet, Fix, Generate tests, Open Quick Chat, or Refactor.
   - Use the keyboard shortcut:
     - On Windows or Linux: <kbd>ALT</kbd>+<kbd>d</kbd>
     - On macOS: <kbd>Option</kbd>+<kbd>d</kbd>
1. In the message box, enter your question and press <kbd>Enter</kbd> or select Send.

If you have selected code in the editor, this selection is included with your question to GitLab Duo Chat.
For example, you can select code and ask Chat, Can you simplify this?.

### Check configuration diagnostics

To check your GitLab Duo configuration diagnostics and system settings, including
system versioning, feature state management, and feature flags:

- In the Chat pane, in the upper-right corner, select Status.

## Use GitLab Duo Chat in VS Code

- Status [added](https://gitlab.com/gitlab-org/gitlab-vscode-extension/-/issues/1712) in the GitLab for VS Code extension 5.29.0.
- [Moved](https://gitlab.com/gitlab-org/gitlab-vscode-extension/-/releases/v7.7.1) to the Secondary Side Bar in GitLab for VS Code 7.7.1 during the GitLab 19.6 release.
- GitLab Duo Non-Agentic Chat section [added](https://gitlab.com/gitlab-org/gitlab-vscode-extension/-/releases/v7.7.1) to the GitLab panel in GitLab for VS Code 7.7.1 during the GitLab 19.6 release.

Prerequisites:

- You've [installed and configured the VS Code extension](https://docs.gitlab.com/editor_extensions/visual_studio_code/setup.md).

To use GitLab Duo Chat in the GitLab for VS Code extension:

1. In VS Code, open a file. The file does not need to be a file in a Git repository.
1. Open Chat by using one of these methods:
   - In the Secondary Side Bar, select GitLab Duo Non-Agentic Chat.
   - In the left sidebar, select GitLab .
     Under GitLab Duo Non-Agentic Chat, select Open GitLab Duo.
     This section is shown only if GitLab Duo Agent Platform is unavailable
     or [turned off in VS Code](by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md).
   - Use the keyboard shortcut:
     - On Windows or Linux: <kbd>Alt</kbd>+<kbd>D</kbd>
     - On macOS: <kbd>Option</kbd>+<kbd>D</kbd>
   - In the Command Palette, run GitLab Duo Non-Agentic Chat: Open chat.
1. In the message box, enter your question and press <kbd>Enter</kbd> or select Send.

If you have selected code in the editor, this selection is included with your question to GitLab Duo Chat.
For example, you can select code and ask Chat, Can you simplify this?.

## Use Chat while working in the editor window

- Introduced as [generally available](https://gitlab.com/groups/gitlab-org/-/work_items/15218) in the GitLab for VS Code extension 5.15.0.
- Insert Snippet [added](https://gitlab.com/gitlab-org/gitlab-vscode-extension/-/merge_requests/2150) in the GitLab for VS Code extension 5.25.0.

To open GitLab Duo Chat in the editor window, use any of these methods:

- From a keyboard shortcut:
  - On Windows and Linux: <kbd>ALT</kbd>+<kbd>c</kbd>
  - On macOS: <kbd>Option</kbd>+<kbd>c</kbd>
- In the currently open file in your IDE, right-click and select
  GitLab Duo Non-Agentic Chat > Open Quick Chat.
  Select some code to provide additional context.
- Open the Command Palette, then select GitLab Duo Non-Agentic Chat: Open Quick Chat.

After Quick Chat opens:

1. In the message box, enter your question. You can also:
   - Type / to display all available commands.
   - Type /re to display /refactor and /reset.
1. To send your question, select Send, or press <kbd>Command</kbd>+<kbd>Enter</kbd>.
1. To interact with the responses, above the code blocks, use the Copy Snippet and Insert Snippet links.
1. To exit chat, select the chat icon in the gutter, or press Escape while focused on the chat.
