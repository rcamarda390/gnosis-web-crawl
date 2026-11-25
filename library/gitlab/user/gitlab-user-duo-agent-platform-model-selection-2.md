---
title: "Agent Platform AI models: Code Review Flow"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/model_selection
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Agent Platform AI models: Code Review Flow."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection-3.md
---

# Agent Platform AI models

> Source: https://docs.gitlab.com/user/duo_agent_platform/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent Platform AI models: Code Review Flow.

## Code Review Flow

- GPT-5.2 and GPT-5.3 Codex [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/5652) as supported models for Code Review Flow on May 26, 2026.
- Claude Sonnet 5 [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/6383) as a supported model for Code Review Flow on August 3, 2026.
- Claude Sonnet 4.5 as a supported model for Code Review Flow [deprecated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/6483) on August 10, 2026 and [removed](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/6621) on August 25, 2026.
- Claude Sonnet 5.5 and Claude Sonnet 5.5 Gemini Enterprise Agent Platform [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7238) as supported models for Code Review Flow on October 5, 2026.
- Separate model settings for Lite and Standard reviews [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/23598)
  as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) in GitLab 19.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md)
  named duo_code_review_standard_flow. Enabled by default.
- Claude Opus 5.5 Gemini Enterprise Agent Platform [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/8303) as a supported model for Standard reviews on November 24, 2026.

> [!flag]
> The availability of separate model settings for Lite and Standard reviews is controlled by a feature flag.
> For more information, see the history.

For Code Review Flow, different models are available for each [review level](https://docs.gitlab.com/user/duo_agent_platform/flows/foundational_flows/code_review/_index.md#review-level).

> [!note]
> If you have [experiment and beta features](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md)
> turned off, only the models in the Lite column apply.

## Code Review Flow (cont. 1)

| Model                                              | Lite (default)[^supported-models-earlier-code-review] | Standard (beta) |
|----------------------------------------------------|-------------------------------------------------------|-----------------|
| Claude Opus 5.5 Gemini Enterprise Agent Platform | No | Yes |
| Claude Sonnet 4.6 | Yes | No |
| Claude Sonnet 5 | Yes | No |
| Claude Sonnet 5.5 | Yes | No |
| Claude Sonnet 5.5 Gemini Enterprise Agent Platform | Yes | Yes |
| GPT-5.2 | Yes | No |
| GPT-5.3 Codex | Yes | No |

[^supported-models-earlier-code-review]: In GitLab 19.0 and earlier, Code Review Flow can use only the [models available](by-subject/gitlab/user/gitlab-user-gitlab-duo-model-selection.md)
    for GitLab Duo Code Review, the non-agentic version.
