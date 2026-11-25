---
title: "GitLab Duo Non-Agentic Chat: In an editor window"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Non-Agentic Chat: In an editor window."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-4.md
---

# GitLab Duo Non-Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Non-Agentic Chat: In an editor window.

## In an editor window

- Introduced as generally available in the [GitLab Duo plugin for JetBrains 3.0.0](https://gitlab.com/groups/gitlab-org/editor-extensions/-/epics/80) and [GitLab for VS Code extension 5.14.0](https://gitlab.com/groups/gitlab-org/-/work_items/15218).

To open GitLab Duo Chat in the editor window, use any of these methods:

- From a keyboard shortcut:
  - On Windows and Linux: <kbd>ALT</kbd>+<kbd>c</kbd>
  - On macOS: <kbd>Option</kbd>+<kbd>c</kbd>
- In an open file in your IDE, select some code,
  then, in the floating toolbar, select GitLab Duo Quick Chat .
- Right-click and select GitLab Duo Chat > Open Quick Chat.

After Quick Chat opens:

1. In the message box, enter your question. You can also:
   - Type / to display all available commands.
   - Type /re to display /refactor and /reset.
1. To send your question, press <kbd>Enter</kbd>.
1. To interact with the responses, use the buttons around the code blocks.
1. To exit chat, either select Escape to close, or press <kbd>Escape</kbd> while focused on the chat.

<div class="video-fallback">
  <a href="https://youtu.be/5JbAM5g2VbQ">View how to use GitLab Duo Quick Chat</a>.
</div>
<figure class="video-container">
  <iframe src="https://www.youtube.com/embed/5JbAM5g2VbQ?si=pm7bTRDCR5we_1IX" frameborder="0" allowfullscreen> </iframe>
</figure>

## Use GitLab Duo Chat in Eclipse

- [Changed](https://gitlab.com/gitlab-org/editor-extensions/gitlab-eclipse-plugin/-/issues/163) from experiment to beta in GitLab 17.11.

Prerequisites:

- You've [installed and configured the GitLab for Eclipse plugin](https://docs.gitlab.com/editor_extensions/eclipse/setup.md).

To use GitLab Duo Chat in the GitLab for Eclipse plugin:

1. Open a project in Eclipse.
1. In the upper right corner, select GitLab Duo Chat , or use the keyboard shortcut:
   - For Windows and Linux: <kbd>Alt</kbd>+<kbd>D</kbd>
   - For macOS: <kbd>Option</kbd>+<kbd>D</kbd>
1. In the message box, enter your question and press <kbd>Enter</kbd> or select Send.

## Configure Chat conversation expiration

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/161997) in GitLab 17.11.

You can configure how long conversations persist before they expire and are automatically deleted.

Prerequisites:

- You must be an administrator.

1. In the upper-right corner, select Admin.
1. In the left sidebar, select GitLab Duo.
1. Select Change configuration.
1. Under GitLab Duo Chat conversations, select either of the following options:
   - After the conversation was last updated.
   - After the conversation was created.
1. Select Save changes.

## IDE shortcuts

When you use Chat in a supported IDE, you can use [keyboard shortcuts](by-subject/gitlab/user/gitlab-user-shortcuts.md).

## Available language models

Different language models can be the source for GitLab Duo Chat.

- On GitLab.com or GitLab Self-Managed, the default GitLab-managed models and
  cloud-based AI Gateway that is hosted by GitLab.
- On GitLab Self-Managed, in GitLab 17.9 and later, [GitLab Duo Self-Hosted with a supported self-hosted model](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/_index.md). Self-hosted models maximize
  security and privacy by making sure nothing is sent to an external model. You can use GitLab-managed models, other supported language models, or bring your own compatible model.

## Input and output length

For each Chat conversation, input and output length is limited:

- Input is limited to 200,000 tokens (roughly 680,000 characters). The input tokens
  include:
  - All the [context that Chat is aware of](by-subject/gitlab/user/gitlab-user-gitlab-duo-context.md).
  - All the previous questions and answers in that conversation.
- Output is limited to 8,192 tokens (roughly 28,600 characters).

## Give feedback

Your feedback is important as GitLab continually enhances the GitLab Duo Chat experience.
Feedback helps customize Chat for your needs and improve its performance for everyone.

To give feedback about a specific response, use the feedback buttons in the response message.
Or, you can add a comment in the [feedback issue](https://gitlab.com/gitlab-org/gitlab/-/issues/430124).
