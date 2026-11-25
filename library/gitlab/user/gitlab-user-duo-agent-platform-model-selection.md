---
title: "Agent Platform AI models"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/model_selection
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Agent Platform AI models."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection-2.md
---

# Agent Platform AI models

> Source: https://docs.gitlab.com/user/duo_agent_platform/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent Platform AI models.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Every GitLab Duo feature uses a default model. GitLab might update default models to optimize performance.
Model changes come from the GitLab AI Gateway and take effect regardless of your GitLab version,
unless otherwise noted.

For some features, you can select a different model, which persists until you change it
or GitLab removes the model from the feature.

## Default models

- [Separate model setting](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/236876) for Code Review Flow introduced in GitLab 19.1.
- Default LLM for Code Review Flow [updated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/5555) to Claude Sonnet 4.6 Vertex on May 20, 2026.
- Default LLM for Code Review Flow [updated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/6422) to Claude Sonnet 5 Vertex on August 6, 2026.
- Default LLM for Business Logic Security Scan [set](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7077) to Claude Sonnet 5 Gemini Enterprise Agent Platform on October 2, 2026.
- Default LLM for Code Review Flow [updated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7238) to Claude Sonnet 5.5 Gemini Enterprise Agent Platform on October 5, 2026.
- [Separate model setting](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/258913) for Recommend Reviewers Flow introduced in GitLab 19.5.
- Default LLM for GitLab Duo Agentic Chat, GitLab Duo Developer, and all other agents [updated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7346) to Claude Sonnet 5.5 Gemini Enterprise Agent Platform on October 7, 2026.
- Default LLM for Recommend Reviewers Flow [updated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7370) to Claude Haiku 5.5 Gemini Enterprise Agent Platform on October 8, 2026.
- Default LLM for Business Logic Security Scan [updated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7534) to Claude Sonnet 5.5 Gemini Enterprise Agent Platform on October 19, 2026.

This table lists the default model for each feature in the Agent Platform.

## Default models (cont. 1)

| Feature | Model |
|-------|--------------|
| GitLab Duo Agentic Chat | Claude Sonnet 5.5 Gemini Enterprise Agent Platform |
| Code Review Flow[^earlier-code-review], [^review-levels] | Claude Sonnet 5.5 Gemini Enterprise Agent Platform |
| Security Review Flow | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Business Logic Security Scan | Claude Sonnet 5.5 Gemini Enterprise Agent Platform |
| Recommend Reviewers Flow | Claude Haiku 5.5 Gemini Enterprise Agent Platform |
| GitLab Duo Developer | Claude Sonnet 5.5 Gemini Enterprise Agent Platform |
| All other agents | Claude Sonnet 5.5 Gemini Enterprise Agent Platform |

[^earlier-code-review]: For GitLab 19.0 or earlier, Code Review Flow uses the [default LLM](by-subject/gitlab/user/gitlab-user-gitlab-duo-model-selection.md)
    set for GitLab Duo Code Review, the non-agentic version.
[^review-levels]: Lite and Standard reviews use the same default model.

## Supported models

Model availability can vary by subscription and trial status.
For information about model availability during trials, see
[GitLab Duo Agent Platform trials](https://docs.gitlab.com/subscriptions/free_trials.md#gitlab-duo-agent-platform-trials).
