---
title: "GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in Visual Studio for Windows"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in Visual Studio for Windows."
relates_to: ["gitlab-user-gitlab-duo-chat", "gitlab-user-gitlab-duo-chat-3", "gitlab-user-gitlab-duo-chat-5"]
---

# GitLab Duo Non-Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in Visual Studio for Windows.

## Use GitLab Duo Chat in Visual Studio for Windows

Prerequisites:

- You've installed and configured the [GitLab for Visual Studio extension](../../editor_extensions/visual_studio/setup.md).

To use GitLab Duo Chat in the GitLab for Visual Studio extension:

1. In Visual Studio, open a file. The file does not need to be a file in a Git repository.
1. Open Chat by using one of the following methods:
   - In the top menu bar, select **Extensions**, and then select **Open Duo Chat**.
   - In the file that you have open in the editor, select some code.
     1. Right-click and select **GitLab Duo Chat**.
     1. Select **Explain selected code** or **Generate Tests**.
1. In the message box, enter your question and press <kbd>Enter</kbd> or select **Send**.

If you have selected code in the editor, this selection is sent along with your question to the AI. This way you can ask questions about this code selection. For instance, `Could you refactor this?`.

## Use GitLab Duo Chat in JetBrains IDEs

Prerequisites:

- You've [installed and configured the GitLab Duo plugin for JetBrains IDEs](../../editor_extensions/jetbrains_ide/setup.md).

To use GitLab Duo Chat in the GitLab Duo plugin for JetBrains IDEs:

1. In a JetBrains IDE, open a project.
1. Open GitLab Duo Chat in either a chat window or an editor window.

## In a chat window

To open GitLab Duo Chat in a chat window, use any of these methods:

- On the right tool window bar, select **GitLab Duo Non-Agentic Chat**.
- From a keyboard shortcut:
  - On Windows and Linux: <kbd>ALT</kbd>+<kbd>d</kbd>
  - On macOS: <kbd>Option</kbd>+<kbd>d</kbd>
- From an open editor file:
  1. Right-click and select **GitLab Duo Chat**.
  1. Select **Open Chat Window**.
- With selected code:
  1. In an editor, select code to include with your command.
  1. Right-click and select **GitLab Duo Chat**.
  1. Select **Explain Code**, **Fix Code**, **Generate Tests**, or **Refactor Code**.
- From a highlighted code issue:
  1. Right-click and select **Show Context Actions**.
  1. Select **Fix with Duo**.
- With a keyboard or mouse shortcut for a GitLab Duo action, which you can set in **Settings** > **Keymap**.

After GitLab Duo Chat opens:

1. In the message box, enter your question. You can also:
   - Type `/` to display all available commands.
   - Type `/re` to display `/refactor` and `/reset`.
1. To send your question, press <kbd>Enter</kbd> or select **Send**.
1. Use the buttons within code blocks in the responses to interact with them.

## In an editor window

{{< history >}}

- Introduced as generally available in the [GitLab Duo plugin for JetBrains 3.0.0](https://gitlab.com/groups/gitlab-org/editor-extensions/-/epics/80) and [GitLab for VS Code extension 5.14.0](https://gitlab.com/groups/gitlab-org/-/work_items/15218).

{{< /history >}}

To open GitLab Duo Chat in the editor window, use any of these methods:

- From a keyboard shortcut:
  - On Windows and Linux: <kbd>ALT</kbd>+<kbd>c</kbd>
  - On macOS: <kbd>Option</kbd>+<kbd>c</kbd>
- In an open file in your IDE, select some code,
  then, in the floating toolbar, select **GitLab Duo Quick Chat** ({{< icon name="tanuki-ai" >}}).
- Right-click and select **GitLab Duo Chat** > **Open Quick Chat**.

After Quick Chat opens:

1. In the message box, enter your question. You can also:
   - Type `/` to display all available commands.
   - Type `/re` to display `/refactor` and `/reset`.
1. To send your question, press <kbd>Enter</kbd>.
1. To interact with the responses, use the buttons around the code blocks.
1. To exit chat, either select **Escape to close**, or press <kbd>Escape</kbd> while focused on the chat.

<div class="video-fallback">
  <a href="https://youtu.be/5JbAM5g2VbQ">View how to use GitLab Duo Quick Chat</a>.
</div>
<figure class="video-container">
  <iframe src="https://www.youtube.com/embed/5JbAM5g2VbQ?si=pm7bTRDCR5we_1IX" frameborder="0" allowfullscreen> </iframe>
</figure>
<!-- Video published on 2024-10-15 -->
