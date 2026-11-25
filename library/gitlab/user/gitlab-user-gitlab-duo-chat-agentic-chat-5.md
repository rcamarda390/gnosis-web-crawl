---
title: "GitLab Duo Agentic Chat: Use GitLab Duo Chat in VS Code"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agentic Chat: Use GitLab Duo Chat in VS Code."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-4.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-6.md
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agentic Chat: Use GitLab Duo Chat in VS Code.

## Use GitLab Duo Chat in VS Code

- [Moved](https://gitlab.com/gitlab-org/gitlab-vscode-extension/-/releases/v7.7.1) to the Secondary Side Bar in GitLab for VS Code 7.7.1 during the GitLab 19.6 release.

Prerequisites:

- [Install and configure the GitLab for VS Code extension](https://docs.gitlab.com/editor_extensions/visual_studio_code/setup.md) version 6.15.1 or later.
- Meet the [GitLab Duo Agent Platform prerequisites](by-subject/gitlab/user/gitlab-user-duo-agent-platform.md).
- Set a [default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#set-a-default-gitlab-duo-namespace).

Turn on GitLab Duo Chat:

1. In VS Code, open the Settings editor:
   - For macOS, press <kbd>Command</kbd>+<kbd>,</kbd>.
   - For Windows or Linux, press <kbd>Control</kbd>+<kbd>,</kbd>.
1. Select Extensions > GitLab > GitLab Duo.
1. Under GitLab › Duo Agent Platform: Enabled, select the
   Enable GitLab Duo Agent Platform checkbox.

Then, to use GitLab Duo Chat:

1. Open the GitLab Duo panel by using one of these methods:
   - In the Secondary Side Bar, select GitLab Duo.
   - In the left sidebar, select GitLab . Under Recent GitLab Duo Chats,
     select a chat, or select Open GitLab Duo if no chats are listed.
   - In the Command Palette, run GitLab: Open GitLab Duo.
1. If you use the classic layout, select the Chat tab.
1. Select Refresh page if prompted.
1. In the message box, enter your question and press <kbd>Enter</kbd> or select Send.

## Use GitLab Duo Chat in JetBrains IDEs

Prerequisites:

- [Install and configure the GitLab Duo plugin for JetBrains IDEs](https://docs.gitlab.com/editor_extensions/jetbrains_ide/setup.md) version 3.11.1 or later.
- Meet the [GitLab Duo Agent Platform prerequisites](by-subject/gitlab/user/gitlab-user-duo-agent-platform.md).
- Set a [default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#set-a-default-gitlab-duo-namespace).

Turn on GitLab Duo Chat:

1. In your JetBrains IDE, go to Settings > Tools > GitLab Duo.
1. Under GitLab Duo Agent Platform, select the Enable GitLab Duo Agent Platform checkbox.
1. Restart your IDE if prompted.

Then, to use GitLab Duo Chat:

1. On the right tool window bar, select GitLab Duo Agent Platform .
1. If you use the classic layout, select the Chat tab.
1. In the message box, enter your question and press <kbd>Enter</kbd> or select Send.

## Use GitLab Duo Chat in Visual Studio

Prerequisites:

- Install and configure the [GitLab for Visual Studio extension](https://docs.gitlab.com/editor_extensions/visual_studio/setup.md) version 0.60.0 or later.
- Meet the [GitLab Duo Agent Platform prerequisites](by-subject/gitlab/user/gitlab-user-duo-agent-platform.md).
- Set a [default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#set-a-default-gitlab-duo-namespace).

Turn on GitLab Duo Chat:

1. In Visual Studio, go to Tools > Options > GitLab.
1. Under GitLab, select General.
1. For Enable Agentic Duo Chat, select True, and then OK.

Then, to use GitLab Duo Chat:

1. Select Extensions > GitLab > Open Agentic Chat.
1. In the message box, enter your question and press Enter.

## Change the layout in your IDE

- New layout [made the default](https://gitlab.com/groups/gitlab-org/editor-extensions/-/epics/243) in GitLab for VS Code 7.2.0 and GitLab Duo plugin for JetBrains IDEs 3.50.0.

In VS Code and JetBrains IDEs, the Agent Platform panel uses the new layout by default.
The new layout has no tabs. You start conversations, view your chat history, and select
an agent and model in the same view.

The classic layout has separate Chat and Flows tabs. Switch to the classic layout to:

- Use the [Software Development Flow](https://docs.gitlab.com/editor_extensions/software_development.md).
- View the flows you have run in your IDE.

Your IDE remembers the layout you select.
Visual Studio uses the classic layout only.
