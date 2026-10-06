---
title: "GitLab Duo Agentic Chat: Have multiple conversations"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Agentic Chat: Have multiple conversations."
relates_to: ["gitlab-user-gitlab-duo-chat-agentic-chat", "gitlab-user-gitlab-duo-chat-agentic-chat-4", "gitlab-user-gitlab-duo-chat-agentic-chat-6"]
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Agentic Chat: Have multiple conversations.

## Have multiple conversations

{{< history >}}

- Multiple conversations [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/556875) in GitLab 18.3.
- Search capability for chat history in the GitLab UI [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/582513) in GitLab 18.9.

{{< /history >}}

You can have an unlimited number of simultaneous conversations with GitLab Duo Chat.

Your conversations synchronize across GitLab Duo Chat in the GitLab UI and your IDE.

1. Open GitLab Duo Chat in the GitLab UI or your IDE.
1. Enter your question and press <kbd>Enter</kbd> or select **Send**.
1. Create a new Chat conversation:

   - In the GitLab UI, you can do either of the following:

     - To create a new conversation with a specific agent:
       1. On the GitLab Duo sidebar, select **Add new chat** ({{< icon name="pencil-square" >}}).
       1. From the dropdown list, select an agent.
     - To create a new conversation with the same agent as the existing conversation,
       in the message box, type `/new` and press <kbd>Enter</kbd> or select **Send**.

     A new Chat conversation replaces the existing one.
   - Under the Chat text box, ensure the **Agentic** toggle is turned on.
   - In your IDE, in the upper-right corner of the message box, select **New chat**
     ({{< icon name="plus" >}}).
1. Enter your question and press <kbd>Enter</kbd> or select **Send**.
1. To view all of your conversations, look at your [chat history](#view-the-chat-history).
1. To switch between conversations, in your chat history, select the
   appropriate conversation.
1. To search for a specific conversation in the chat history:
   - GitLab UI: In the **Search for a thread** text box, enter your search term.
   - IDE: In the **Search chats** text box, enter your search term.

Because of LLM context window limits, conversations are truncated to 200,000 tokens
(roughly 800,000 characters) each.

## Delete a conversation

{{< history >}}

- Ability to delete a conversation [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/545289) in GitLab 18.2.

{{< /history >}}

1. In the GitLab UI or your IDE, select the [chat history](#view-the-chat-history).
1. In the history, select **Delete this chat** ({{< icon name="remove" >}}).

Individual conversations expire and are automatically deleted after 30 days of inactivity.

## Customize GitLab Duo Chat in your local environment

Customize how GitLab Duo Chat behaves in your local environment by providing instructions that
reflect your coding style, team practices, and project requirements.

GitLab Duo Chat supports two approaches:

- [Custom rules](../duo_agent_platform/customize/custom_rules.md) in `chat-rules.md`: For GitLab only.
  Best for personal preferences and team standards.
- [Shared rules in `AGENTS.md`](../duo_agent_platform/customize/agents_md.md): For GitLab and other AI
  tools that support the `AGENTS.md` specification. Best for project context, monorepo organization,
  and directory-specific conventions.

You can use both files simultaneously. GitLab Duo Chat applies instructions from all available rule
files.

Learn more about how to [customize GitLab Duo](../duo_agent_platform/customize/_index.md).
