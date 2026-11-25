---
title: "GitLab Duo AI models"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/model_selection
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo AI models."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-model-selection-2.md
---

# GitLab Duo AI models

> Source: https://docs.gitlab.com/user/gitlab_duo/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo AI models.

- Tier: Premium, Ultimate
- Add-on: GitLab Duo Core, Pro, or Enterprise
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Every GitLab Duo feature uses a default model. GitLab might update default models to optimize performance.
Model changes come from the GitLab AI Gateway and take effect regardless of your GitLab version.

You can select a different model for a feature, which persists until you change it
or GitLab removes the model from the feature.

## Default models

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/614057) model setting for GitLab Duo Code Review to Non-Agentic Code Review in GitLab 19.4.
- Default LLM for GitLab Duo Code Review [updated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7896) to Claude Sonnet 4.5 Bedrock on November 11, 2026.

The following table lists the default model for each GitLab Duo feature.

| Feature | Model |
|---------|---------------|
| Code Suggestions | |
| Code Generation | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Code Completion | Codestral 25.08 Fireworks |
| GitLab Duo Chat | |
| General Chat | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Code Explanation | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Test Generation | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Refactor Code | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Fix Code | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Root Cause Analysis | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| GitLab Duo for merge requests | |
| Merge Commit Message Generation | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Merge Request Summary | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Code Review Summary | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Non-Agentic Code Review | Claude Sonnet 4.5 Bedrock |
| Other GitLab Duo features | |
| Vulnerability Explanation | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Vulnerability Resolution | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Discussion Summary | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| GitLab Duo for CLI | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |

## Supported models

- Model setting for GitLab Duo Code Review [changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/614057) to Non-Agentic Code Review in GitLab 19.4.
- Claude Sonnet 4.5 Bedrock [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7896) and Claude Sonnet 4.5 and Claude Sonnet 4.5 Gemini Enterprise Agent Platform [removed](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7896) as supported models for GitLab Duo Code Review on November 11, 2026.
- Claude Sonnet 4.5 for Code Suggestions [changed](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7483) to Claude Sonnet 4.5 Bedrock on November 13, 2026.

The following tables list the models you can select for each feature.

## Code Suggestions

| Model | Code Generation | Code Completion |
|------------|-----------------|-----------------|
| Claude Sonnet 4.5 Bedrock | Yes | Yes |
| Claude Sonnet 4.6 | Yes | No |
| Claude Sonnet 4.6 Bedrock | Yes | No |
| Claude Sonnet 4.6 Gemini Enterprise Agent Platform | Yes | No |
| Claude Sonnet 5.5 | No | Yes |
| Claude Sonnet 5.5 Gemini Enterprise Agent Platform | No | Yes |
| Codestral 25.01 Fireworks | No | Yes |
| Codestral 25.08 Fireworks | No | Yes |
| Codestral 25.08 Gemini Enterprise Agent Platform | No | Yes |

## GitLab Duo Non-Agentic Chat

| Model | General Chat | Code Explanation | Test Generation | Refactor Code | Fix Code | Root Cause Analysis |
|------------|--------------|------------------|-----------------|---------------|----------|---------------------|
| Claude Haiku 4.5 | Yes | No | | | No | |
| Claude Sonnet 3 | No | | | No | | Yes |
| Claude Sonnet 4.6 | Yes | Yes | Yes | Yes | Yes | Yes |
| Claude Sonnet 4.6 Gemini Enterprise Agent Platform | Yes | Yes | Yes | Yes | Yes | |
