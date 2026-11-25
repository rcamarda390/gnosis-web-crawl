---
title: "GitLab Duo Non-Agentic Chat"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Non-Agentic Chat."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-2.md
---

# GitLab Duo Non-Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Non-Agentic Chat.

- Tier: Premium, Ultimate
- Add-on: GitLab Duo Pro or Enterprise, GitLab Duo with Amazon Q
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated, GitLab Dedicated for Government

Model information:

- [Default LLM](by-subject/gitlab/user/gitlab-user-gitlab-duo-model-selection.md)
- LLM for Amazon Q: Amazon Q Developer
- Available on [GitLab Duo with self-hosted models](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/_index.md)

- Changed to require GitLab Duo add-on in GitLab 17.6 and later.
- [Added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/201721) to GitLab Duo Core in GitLab 18.3.
- [Updated default LLM](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/issues/1541) to Claude Sonnet 4.5 in GitLab 18.6.
- Access to GitLab Duo Non-Agentic Chat removed for GitLab Duo Core customers on May 21, 2026 as part of GitLab 19.0, with a feature flag named no_duo_classic_for_duo_core_users. Enabled by default.

> [!flag]
> The removal of access for GitLab Duo Core customers is controlled by a feature flag.
> For more information, see the history.

GitLab Duo Chat is an AI assistant that accelerates development with
contextual, conversational AI. This non-agentic Chat:

- Explains code and suggests improvements directly in your development environment.
- Analyzes code, merge requests, issues, and other GitLab artifacts.
- Generates code, tests, and documentation based on your requirements and codebase.
- Integrates directly in the GitLab UI, Web IDE, VS Code, JetBrains IDEs, and Visual Studio.
- Can include information from your repositories and projects to deliver targeted improvements.

<i class="fa-youtube-play" aria-hidden="true"></i> [Watch an overview](https://www.youtube.com/watch?v=ZQBAuf-CTAY)

Learn about [GitLab Duo Agentic Chat](by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md).

## Access for GitLab Duo Core users

From May 21, 2026, GitLab Duo Core users on all GitLab versions do not have access to
GitLab Duo Non-Agentic Chat.

Instead, you can either:

- Use [GitLab Duo Agentic Chat](by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md) as part of the GitLab Duo Agent Platform.

  If you used Non-Agentic Chat with the Web IDE or Eclipse, you must use a
  different IDE.
- Purchase GitLab Duo Pro or Enterprise.

## Supported editor extensions

You can use GitLab Duo Chat in:

- The GitLab UI
- [The GitLab Web IDE (VS Code in the cloud)](https://docs.gitlab.com/project/web_ide/_index.md)

You can also use GitLab Duo Chat in these IDEs by installing an editor extension:

- [VS Code](https://docs.gitlab.com/editor_extensions/visual_studio_code/setup.md)
- [JetBrains](https://docs.gitlab.com/editor_extensions/jetbrains_ide/setup.md)
- [Eclipse](https://docs.gitlab.com/editor_extensions/eclipse/setup.md)
- [Visual Studio](https://docs.gitlab.com/editor_extensions/visual_studio/setup.md)

> [!note]
> If you have GitLab Self-Managed: Use GitLab 17.2 and later for the best user experience and results. Earlier versions may continue to work, but the experience might be degraded.
