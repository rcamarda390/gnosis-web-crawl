---
title: "GitLab Duo AI models"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/model_selection
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo AI models."
relates_to: ["gitlab-user-gitlab-duo-model-selection-2"]
---

# GitLab Duo AI models

> Source: https://docs.gitlab.com/user/gitlab_duo/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo AI models.

{{< details >}}

- Tier: Premium, Ultimate
- Add-on: GitLab Duo Core, Pro, or Enterprise
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Every GitLab Duo feature uses a default model. GitLab might update default models to optimize performance.
Model changes come from the GitLab AI Gateway and take effect regardless of your GitLab version.

You can select a different model for a feature, which persists until you change it.

## Default models

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/614057) model setting for GitLab Duo Code Review to **Non-Agentic Code Review** in GitLab 19.4.

{{< /history >}}

The following table lists the default model for each GitLab Duo feature.

| Feature | Model |
|---------|---------------|
| **Code Suggestions** | |
| Code Generation | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Code Completion | Codestral 25.08 Fireworks |
| **GitLab Duo Chat** | |
| General Chat | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Code Explanation | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Test Generation | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Refactor Code | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Fix Code | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Root Cause Analysis | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| **GitLab Duo for merge requests** | |
| Merge Commit Message Generation | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Merge Request Summary | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Code Review Summary | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Non-Agentic Code Review | Claude Sonnet 4.5 Gemini Enterprise Agent Platform |
| **Other GitLab Duo features** | |
| Vulnerability Explanation | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Vulnerability Resolution | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Discussion Summary | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| GitLab Duo for CLI | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |

## Supported models

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/614057) model setting for GitLab Duo Code Review to **Non-Agentic Code Review** in GitLab 19.4.

{{< /history >}}

The following tables list the models you can select for each feature.

## Code Suggestions

| Model | Code Generation | Code Completion |
|------------|-----------------|-----------------|
| Claude Sonnet 4.5 | {{< yes >}} | {{< yes >}} |
| Codestral 25.01 Fireworks | {{< no >}} | {{< yes >}} |
| Codestral 25.08 Fireworks | {{< no >}} | {{< yes >}} |
| Codestral 25.08 Gemini Enterprise Agent Platform | {{< no >}} | {{< yes >}} |
| Gemini 2.5 Flash Gemini Enterprise Agent Platform | {{< yes >}} | {{< no >}} |

## GitLab Duo Non-Agentic Chat

| Model | General Chat | Code Explanation | Test Generation | Refactor Code | Fix Code | Root Cause Analysis |
|------------|--------------|------------------|-----------------|---------------|----------|---------------------|
| Claude Haiku 4.5 | {{< yes >}} | {{< no >}} | | | {{< no >}} | |
| Claude Sonnet 3 | {{< no >}} | | | {{< no >}} | | {{< yes >}} |
| Claude Sonnet 4.5 | {{< yes >}} | {{< yes >}} | {{< yes >}} | {{< yes >}} | {{< yes >}} | {{< yes >}} |
| Claude Sonnet 4.5 Gemini Enterprise Agent Platform | {{< yes >}} | {{< yes >}} | {{< yes >}} | {{< yes >}} | {{< yes >}} |  |
| Claude Sonnet 4.6 | {{< yes >}} | {{< yes >}} | {{< yes >}} | {{< yes >}} | {{< yes >}} | {{< yes >}} |
| Claude Sonnet 4.6 Gemini Enterprise Agent Platform | {{< yes >}} | {{< yes >}} | {{< yes >}} | {{< yes >}} | {{< yes >}} |  |
