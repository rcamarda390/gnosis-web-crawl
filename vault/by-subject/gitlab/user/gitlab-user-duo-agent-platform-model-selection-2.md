---
title: "Agent Platform AI models: Supported models"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/model_selection
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Agent Platform AI models: Supported models."
relates_to: ["gitlab-user-duo-agent-platform-model-selection", "gitlab-user-duo-agent-platform-model-selection-3"]
---

# Agent Platform AI models

> Source: https://docs.gitlab.com/user/duo_agent_platform/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Agent Platform AI models: Supported models.

## Supported models

{{< history >}}

- GPT-5.2 and GPT-5.3 Codex [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/5652) as supported models for Code Review Flow on May 26, 2026.
- Claude Sonnet 5 [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/6383) as a supported model for Code Review Flow on August 3, 2026.
- Claude Sonnet 4.5 as a supported model for Code Review Flow [deprecated](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/6483) on August 10, 2026 and [removed](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/6621) on August 25, 2026.
- GLM 5.3, Kimi K3, and MiniMax M3 [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/6930) as supported models for GitLab Duo Agentic Chat and all other agents on September 16, 2026.
- GPT-6 Sol and GPT-6 Luna [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7062) as supported models for GitLab Duo Agentic Chat and all other agents on September 22, 2026.
- Claude Sonnet 5.5 [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7129) as a supported model for GitLab Duo Agentic Chat and all other agents on September 28, 2026.
- GPT-6.1 Sol [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7169) as a supported model for GitLab Duo Agentic Chat and all other agents on September 29, 2026.
- Claude Sonnet 4.6 and Claude Sonnet 5 [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7077) as supported models for Business Logic Security Scan on October 2, 2026.

## Supported models (cont. 1)

- Claude Sonnet 5.5 and Claude Sonnet 5.5 Gemini Enterprise Agent Platform [added](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/merge_requests/7238) as supported models for Code Review Flow on October 5, 2026.

{{< /history >}}

This table lists the models you can select for features
in the Agent Platform.

## Supported models (cont. 2)

| Model                       | GitLab Duo<br> Agentic Chat | Code Review Flow[^supported-models-earlier-code-review] | Security Review Flow | Business Logic Security Scan[^bl-security-experiment] | Recommend Reviewers Flow | All other agents |
|-----------------------------|-------------------------|------------------|----------------------|------------------------------|--------------------------|------------------|
| Claude Fable 5[^model-subject-limited] | {{< yes >}}             | {{< no >}}       | {{< no >}}           | {{< no >}}                   | {{< no >}}               | {{< yes >}}      |
| Claude Fable 5.1[^model-subject-limited] | {{< yes >}}             | {{< no >}}       | {{< no >}}           | {{< no >}}                   | {{< no >}}               | {{< yes >}}      |
| Claude Sonnet 4.5           | {{< yes >}}             | {{< no >}}      | {{< yes >}}          | {{< no >}}                   | {{< no >}}               | {{< yes >}}      |
| Claude Sonnet 4.6           | {{< yes >}}             | {{< yes >}}      | {{< yes >}}          | {{< yes >}}                  | {{< no >}}               | {{< yes >}}      |
| Claude Sonnet 5             | {{< yes >}}             | {{< yes >}}      | {{< no >}}           | {{< yes >}}                  | {{< yes >}}              | {{< yes >}}      |
| Claude Sonnet 5.5           | {{< yes >}}             | {{< yes >}}       | {{< no >}}           | {{< no >}}                   | {{< yes >}}              | {{< yes >}}      |
| Claude Haiku 4.5            | {{< yes >}}             | {{< no >}}       | {{< no >}}           | {{< no >}}                   | {{< yes >}}              | {{< yes >}}      |
| Claude Opus 4.5             | {{< yes >}}             | {{< no >}}       | {{< no >}}           | {{< no >}}                   | {{< no >}}               | {{< yes >}}      |
