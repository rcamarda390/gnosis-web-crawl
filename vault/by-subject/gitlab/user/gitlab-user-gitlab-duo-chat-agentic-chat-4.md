---
title: "GitLab Duo Agentic Chat: Use GitLab Duo Chat in VS Code"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Agentic Chat: Use GitLab Duo Chat in VS Code."
relates_to: ["gitlab-user-gitlab-duo-chat-agentic-chat", "gitlab-user-gitlab-duo-chat-agentic-chat-3", "gitlab-user-gitlab-duo-chat-agentic-chat-5"]
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Agentic Chat: Use GitLab Duo Chat in VS Code.

## Use GitLab Duo Chat in VS Code

Prerequisites:

- [Install and configure the GitLab for VS Code extension](../../editor_extensions/visual_studio_code/setup.md) version 6.15.1 or later.
- Meet the [GitLab Duo Agent Platform prerequisites](../duo_agent_platform/_index.md#prerequisites).
- Set a [default GitLab Duo namespace](../profile/preferences.md#set-a-default-gitlab-duo-namespace).

Turn on GitLab Duo Chat:

1. In VS Code, open the Settings editor:
   - For macOS, press <kbd>Command</kbd>+<kbd>,</kbd>.
   - For Windows or Linux, press <kbd>Control</kbd>+<kbd>,</kbd>.
1. Select **Extensions** > **GitLab** > **GitLab Duo**.
1. Under **GitLab › Duo Agent Platform: Enabled**, select the
   **Enable GitLab Duo Agent Platform** checkbox.

Then, to use GitLab Duo Chat:

1. In the left sidebar, select **GitLab Duo Agent Platform** ({{< icon name="duo-agentic-chat" >}}).
1. Select the **Chat** tab.
1. Select **Refresh page** if prompted.
1. In the message box, enter your question and press <kbd>Enter</kbd> or select **Send**.

## Use GitLab Duo Chat in JetBrains IDEs

Prerequisites:

- [Install and configure the GitLab Duo plugin for JetBrains IDEs](../../editor_extensions/jetbrains_ide/setup.md) version 3.11.1 or later.
- Meet the [GitLab Duo Agent Platform prerequisites](../duo_agent_platform/_index.md#prerequisites).
- Set a [default GitLab Duo namespace](../profile/preferences.md#set-a-default-gitlab-duo-namespace).

Turn on GitLab Duo Chat:

1. In your JetBrains IDE, go to **Settings** > **Tools** > **GitLab Duo**.
1. Under **GitLab Duo Agent Platform**, select the **Enable GitLab Duo Agent Platform** checkbox.
1. Restart your IDE if prompted.

Then, to use GitLab Duo Chat:

1. On the right tool window bar, select **GitLab Duo Agent Platform** ({{< icon name="duo-agentic-chat" >}}).
1. Select the **Chat** tab.
1. In the message box, enter your question and press <kbd>Enter</kbd> or select **Send**.

## Use GitLab Duo Chat in Visual Studio

Prerequisites:

- Install and configure the [GitLab for Visual Studio extension](../../editor_extensions/visual_studio/setup.md) version 0.60.0 or later.
- Meet the [GitLab Duo Agent Platform prerequisites](../duo_agent_platform/_index.md#prerequisites).
- Set a [default GitLab Duo namespace](../profile/preferences.md#set-a-default-gitlab-duo-namespace).

Turn on GitLab Duo Chat:

1. In Visual Studio, go to **Tools** > **Options** > **GitLab**.
1. Under **GitLab**, select **General**.
1. For **Enable Agentic Duo Chat**, select **True**, and then **OK**.

Then, to use GitLab Duo Chat:

1. Select **Extensions** > **GitLab** > **Open Agentic Chat**.
1. In the message box, enter your question and press **Enter**.

## View the chat history

{{< history >}}

- Chat history [introduced](https://gitlab.com/groups/gitlab-org/-/epics/17922) on IDEs in GitLab 18.2.
- [Added](https://gitlab.com/gitlab-org/gitlab/-/issues/556875) for GitLab UI in GitLab 18.3.

{{< /history >}}

To view your chat history:

- In the GitLab UI, on the GitLab Duo sidebar, select **GitLab Duo Chat history**
  ({{< icon name="history" >}}).

- In your IDE, in the upper-right corner of the message box, select
  **Chat history** ({{< icon name="history" >}}).

In the GitLab UI, all of the conversations in your chat history are visible.

In your IDE, the last 20 conversations are visible. [Issue 1308](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/issues/1308) proposes to change this.
