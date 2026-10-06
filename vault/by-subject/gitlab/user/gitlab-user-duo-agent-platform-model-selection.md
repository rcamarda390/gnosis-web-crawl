---
title: "Agent Platform AI models"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/model_selection
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Agent Platform AI models."
relates_to: ["gitlab-user-duo-agent-platform-model-selection-2"]
---

# Agent Platform AI models

> Source: https://docs.gitlab.com/user/duo_agent_platform/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Agent Platform AI models.

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Every GitLab Duo feature uses a default model. GitLab might update default models to optimize performance.
Model changes come from the GitLab AI Gateway and take effect regardless of your GitLab version,
unless otherwise noted.

For some features, you can select a different model, which persists until you change it.

## Default models

{{< history >}}

- [Separate model setting](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/236876) for Code Review Flow introduced in GitLab 19.1.
- Default LLM for Code Review Flow [updated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/5555) to Claude Sonnet 4.6 Vertex on May 20, 2026.
- Default LLM for Code Review Flow [updated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/6422) to Claude Sonnet 5 Vertex on August 6, 2026.
- Default LLM for Business Logic Security Scan [set](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7077) to Claude Sonnet 5 Gemini Enterprise Agent Platform on October 2, 2026.
- Default LLM for Code Review Flow [updated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7238) to Claude Sonnet 5.5 Gemini Enterprise Agent Platform on October 5, 2026.
- [Separate model setting](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/258913) for Recommend Reviewers Flow introduced in GitLab 19.5.

{{< /history >}}

This table lists the default model for each feature in the Agent Platform.

| Feature | Model |
|-------|--------------|
| GitLab Duo Agentic Chat | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Code Review Flow[^earlier-code-review] | Claude Sonnet 5.5 Gemini Enterprise Agent Platform |
| Security Review Flow | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |
| Business Logic Security Scan[^bl-security-experiment] | Claude Sonnet 5 Gemini Enterprise Agent Platform |
| Recommend Reviewers Flow | Claude Haiku 4.5 Gemini Enterprise Agent Platform |
| All other agents | Claude Sonnet 4.6 Gemini Enterprise Agent Platform |

## Default models (cont. 1)

[^earlier-code-review]: For GitLab 19.0 or earlier, Code Review Flow uses the [default LLM](../gitlab_duo/model_selection.md#default-models)
    set for GitLab Duo Code Review, the non-agentic version.
[^bl-security-experiment]: [Business Logic Security Scan](../application_security/business_logic_scanning/_index.md) is an [experiment](../../policy/development_stages_support.md#experiment). It's available only when the `bl_security_analyzer` feature flag is enabled and [experiment and beta features](../gitlab_duo/turn_on_off.md#turn-on-beta-and-experimental-features) are turned on.
