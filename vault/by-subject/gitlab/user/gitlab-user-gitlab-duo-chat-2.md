---
title: "GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in the GitLab UI"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in the GitLab UI."
relates_to: ["gitlab-user-gitlab-duo-chat", "gitlab-user-gitlab-duo-chat-3"]
---

# GitLab Duo Non-Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Non-Agentic Chat: Use GitLab Duo Chat in the GitLab UI.

## Use GitLab Duo Chat in the GitLab UI

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/562168) to be available on all pages in the GitLab UI for GitLab.com in GitLab 18.5.
- New navigation and GitLab Duo sidebar introduced on GitLab.com in GitLab 18.6 with a [flag](../../administration/feature_flags/_index.md) named `paneled_view`. Enabled by default.
- Previous navigation instructions removed in GitLab 18.7.
- New navigation and GitLab Duo sidebar [generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/574049) in GitLab 18.8. Feature flag `paneled_view` removed.

{{< /history >}}

Prerequisites:

- You must have access to GitLab Duo Chat and GitLab Duo must be turned on.
- On GitLab Self-Managed, you must be where Chat is available. It is not available on:
  - The **Your work** pages, like the To-Do List.
  - Your **User settings** page.
  - The **Help** menu.

To use Chat in the GitLab UI:

1. In the top bar, select **Search or go to** and find your project.
1. On the GitLab Duo sidebar, select either **New GitLab Duo Chat**
   ({{< icon name="pencil-square" >}}) or **Current GitLab Duo Chat**
   ({{< icon name="duo-chat" >}}).
   A Chat conversation opens in the GitLab Duo sidebar on the right side of your screen.
1. Under the Chat text box, turn off the **Agentic** toggle.
1. Enter your question in the message box and press <kbd>Enter</kbd> or select **Send**.
   - You can provide additional [context](../gitlab_duo/context.md)
     for your chat.
   - It might take a few seconds for the interactive AI chat to produce an answer.
1. Optional. You can:
   - Ask a follow-up question.
   - Start [another conversation](#have-multiple-conversations).

To ask a new, unrelated question, type `/reset` and select **Send** to clear the context.

## View the Chat history

The 25 most recent messages are retained in the chat history.

On the GitLab Duo sidebar, select **GitLab Duo Chat history** ({{< icon name="history" >}}).

## Have multiple conversations

{{< history >}}

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/16108) in GitLab 17.10 [with a feature flag](../../administration/feature_flags/_index.md) named `duo_chat_multi_thread`. Disabled by default.
- [Enabled on GitLab Self-Managed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/187443) in GitLab 17.11.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/190042) in GitLab 18.1. Feature flag `duo_chat_multi_thread` removed.
- Search capability for chat history in the GitLab UI [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/582513) in GitLab 18.9.

{{< /history >}}

In GitLab 17.10 and later, you can have an unlimited number of simultaneous conversations with Chat.

1. Create a new Chat conversation by doing either of the following:

   - On the GitLab Duo sidebar, select **New GitLab Duo Chat** ({{< icon name="pencil-square" >}}).
   - In the message box, type `/new` and press <kbd>Enter</kbd> or select **Send**.

   A new Chat conversation replaces the previous one.
1. Under the Chat text box, turn off the **Agentic** toggle.
1. To view all of your conversations, view the [Chat history](#view-the-chat-history).
1. To switch between conversations, in your Chat history, select the appropriate conversation.
1. In the GitLab UI, to search for a specific conversation in the chat history,
   in the **Search for a thread** text box, enter your search term.

Every conversation persists an unlimited number of messages. However, only the last 25 messages are sent to the LLM to fit the content in the LLM's context window.

Conversations created before this feature was enabled are not visible in the Chat history.

## Delete a conversation

To delete a conversation:

1. Select the [Chat history](#view-the-chat-history).
1. In the history, select **Delete this chat** ({{< icon name="remove" >}}).

By default, individual conversations expire and are automatically deleted after 30 days of inactivity.

However, administrators can [change this expiration period](#configure-chat-conversation-expiration).
