---
title: "GitLab Duo Agentic Chat: Use GitLab Duo Chat in the GitLab UI (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agentic Chat: Use GitLab Duo Chat in the GitLab UI (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-2.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-4.md
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agentic Chat: Use GitLab Duo Chat in the GitLab UI (cont. 1).

## Use GitLab Duo Chat in the GitLab UI (cont. 1)

1. Under the chat text box, ensure the Agentic toggle is turned on.
1. Enter your question in the chat text box and press <kbd>Enter</kbd> or select Send.
   - You can provide additional [context](by-subject/gitlab/user/gitlab-user-duo-agent-platform-context.md) for your chat.
   - It might take a few seconds for the interactive AI chat to produce an answer.
1. Optional. You can:
   - Select Retry to try to get a different answer
     to your question. Use the arrows to select from the original or retry answers to continue the conversation.
   - Ask a follow-up question.
   - Start another conversation.

If you reload the webpage you are on, or go to another webpage, Chat remembers your
most recent conversation, and that conversation is still active in the Chat drawer.

#### Foundational flows

- Triggering foundational flows in a GitLab Duo Agentic Chat conversation [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/20484) in GitLab 19.2 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named agentic_foundational_flow_tool. Enabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/605446) in GitLab 19.5. Feature flag agentic_foundational_flow_tool removed.

Where appropriate, the following foundational flows can be triggered from an Agentic Chat conversation to answer a question or accomplish a goal.

- [Developer Flow](https://docs.gitlab.com/user/project/merge_requests/developer.md#use-the-flow-in-agentic-chat)
- [Code Review Flow](https://docs.gitlab.com/user/duo_agent_platform/flows/foundational_flows/code_review/_index.md#use-the-flow)
- [Fix CI/CD Pipeline Flow](https://docs.gitlab.com/ci/pipelines/fix_pipeline.md#fix-the-pipeline-in-a-merge-request)

#### Trigger a flow with a slash command

## Use GitLab Duo Chat in the GitLab UI (cont. 2)

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/252920) in GitLab 19.4 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named duo_chat_flow_commands. Disabled by default.
- [Enabled on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/work_items/629298) in GitLab 19.4.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/629298) in GitLab 19.5.

In GitLab Duo Agentic Chat, you can start a flow with a slash command. Use a flow command when a flow does not have a configured automation, or when you want to start the flow yourself instead of waiting for an automation.

Prerequisites:

- You must have Chat open in a project. Flow commands are not available outside a project.
- The flow must be [turned on in the project](https://docs.gitlab.com/user/duo_agent_platform/flows/custom.md#turn-on-a-flow).

> [!warning]
> If you trigger a flow with a slash command, it has write access to the GitLab API and to Git.
> The flow can commit and push changes, and post comments on issues and merge requests.
> Unlike Chat, a flow does not ask you to approve these actions.
> Tool approvals apply to the Chat session only, not to flows that the session starts.
> Each flow run also uses [compute minutes](https://docs.gitlab.com/ci/pipelines/compute_minutes.md), because flows started from the GitLab UI run as a CI/CD pipeline.

To trigger a flow from Chat:
