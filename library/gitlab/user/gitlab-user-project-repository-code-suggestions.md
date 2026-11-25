---
title: "Code Suggestions"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/repository/code_suggestions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Code Suggestions."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-repository-code-suggestions-2.md
---

# Code Suggestions

> Source: https://docs.gitlab.com/user/project/repository/code_suggestions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Code Suggestions.

- Tier: [Free](https://docs.gitlab.com/subscriptions/gitlab_credits.md#for-the-free-tier), Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated, GitLab Dedicated for Government

Model information:

- [Default LLM](by-subject/gitlab/user/gitlab-user-gitlab-duo-model-selection.md)
- LLM for Amazon Q: Amazon Q Developer
- Available on [GitLab Duo with self-hosted models](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/_index.md)

## Code Suggestions (continued 1)

- [Changed](https://gitlab.com/gitlab-org/fulfillment/meta/-/issues/2031) to require the GitLab Duo Pro add-on on February 15, 2024. Previously, this feature was included with Premium and Ultimate subscriptions.
- [Changed](https://gitlab.com/gitlab-org/fulfillment/meta/-/issues/2031) to require the GitLab Duo Pro or GitLab Duo Enterprise add-on for all supported GitLab versions starting October 17, 2024.
- [Introduced support for Fireworks AI-hosted Qwen2.5 code completion model](https://gitlab.com/groups/gitlab-org/-/work_items/15850) in GitLab 17.6, with a flag named fireworks_qwen_code_completion.
- [Removed](https://gitlab.com/gitlab-org/gitlab/-/work_items/525573) support for Qwen2.5 code completion model in GitLab 17.11. Feature flag fireworks_qwen_code_completion removed.
- Enabled Fireworks hosted Codestral by default via the feature flag use_fireworks_codestral_code_completion in GitLab 17.11.
- Changed to include GitLab Duo Core in GitLab 18.0.
- Enabled Fireworks hosted Codestral as the default model in GitLab 18.1. Feature flag use_fireworks_codestral_code_completion removed.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/545489) the default model for code generation to Claude Sonnet 4 in GitLab 18.2.
- [Removed](https://gitlab.com/gitlab-org/gitlab/-/issues/462750) feature flag code_suggestions_context in GitLab 18.6.
- Available on the Free tier on GitLab.com with GitLab Credits in GitLab 18.10.
- Changed GitLab Duo Core user access to Code Suggestions. Now available as part of the GitLab Duo Agent Platform starting in GitLab 19.0.

> [!note]
> Code Suggestions is available for:
>
> - GitLab Duo Agent Platform. Billing is [usage-based](https://docs.gitlab.com/subscriptions/gitlab_credits.md).
> - GitLab Duo Pro or Enterprise, GitLab Duo with Amazon Q. Billing is based on your add-on.

Use GitLab Duo Code Suggestions to write code more efficiently by using generative AI to suggest code while you're developing.

## Code Suggestions (continued 2)

- <i class="fa-youtube-play" aria-hidden="true"></i>
  [View a click-through demo](https://gitlab.navattic.com/code-suggestions).
- <i class="fa-youtube-play" aria-hidden="true"></i> [Watch an overview](https://youtu.be/ds7SG1wgcVM)

## Prerequisites

- [GitLab Duo Core is on](by-subject/gitlab/user/gitlab-user-gitlab-duo-turn-on-off.md).
- [Code Suggestions is set up](https://docs.gitlab.com/user/project/repository/set_up.md) in your IDE.
- You have a [default GitLab Duo namespace](https://docs.gitlab.com/profile/preferences.md#namespace-resolution-in-your-local-environment)
  set, or have a project open that has GitLab Duo access.

> [!note]
> GitLab Duo requires GitLab 17.2 or later. For GitLab Duo Core access, and for the best user experience and results,
> [upgrade to GitLab 18.0 or later](https://docs.gitlab.com/update/_index.md). Earlier versions might continue to work, however the experience might be degraded.

## Use Code Suggestions

To use Code Suggestions:

1. Open a project in your IDE.
1. Author your code.
   As you type, suggestions are displayed. Code Suggestions provides code snippets
   or completes the current line, depending on the cursor position.

1. Describe the requirements in natural language.
   Code Suggestions generates functions and code snippets based on the context provided.

1. When you receive a suggestion, you can do any of the following:
   - To accept a suggestion, press <kbd>Tab</kbd>.
   - To accept a partial suggestion, press either <kbd>Control</kbd>+<kbd>Right arrow</kbd> or <kbd>Command</kbd>+<kbd>Right arrow</kbd>.
   - To reject a suggestion, press <kbd>Esc</kbd>. In Neovim, press <kbd>Control</kbd>+<kbd>E</kbd> to exit the menu.
   - To ignore a suggestion, keep typing as you usually would.
