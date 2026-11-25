---
title: "Agent Platform AI models: Agentic Chat and other features (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/model_selection
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Agent Platform AI models: Agentic Chat and other features (cont. 3)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection-3.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection-5.md
---

# Agent Platform AI models

> Source: https://docs.gitlab.com/user/duo_agent_platform/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent Platform AI models: Agentic Chat and other features (cont. 3).

## Agentic Chat and other features (cont. 3)

| Model                       | GitLab Duo<br> Agentic Chat | Security Review Flow | Business Logic Security Scan | Recommend Reviewers Flow | All other agents |
|-----------------------------|-------------------------|----------------------|------------------------------|--------------------------|------------------|
| Claude Fable 5[^model-subject-limited] | Yes | No | No | No | Yes |
| Claude Fable 5.1[^model-subject-limited] | Yes | No | No | No | Yes |
| Claude Fable 5.2[^model-subject-limited] | Yes | No | No | No | Yes |
| Claude Mythos 5.1[^model-subject-limited], [^mythos-availability] | No | No | Yes | No | No |
| Claude Mythos 5.2[^model-subject-limited], [^mythos-availability] | No | No | Yes | No | No |
| Claude Sonnet 4.6 | Yes | Yes | Yes | No | Yes |
| Claude Sonnet 5 | Yes | No | Yes | Yes | Yes |
| Claude Sonnet 5.5 | Yes | No | Yes | Yes | Yes |
| Claude Haiku 4.5 | Yes | No | No | Yes | Yes |
| Claude Haiku 5.5 | Yes | No | No | Yes | Yes |
| Claude Opus 4.5 | Yes | No | No | No | Yes |
| Claude Opus 4.6 | Yes | No | No | No | Yes |
| Claude Opus 4.7 | Yes | No | No | No | Yes |
| Claude Opus 4.8 | Yes | No | No | No | Yes |
| Claude Opus 5 | Yes | No | No | No | Yes |
| Claude Opus 5.5 | Yes | Yes | Yes | No | Yes |
| Gemini 3.5 Flash | Yes | No | No | No | Yes |
| Gemini 3.6 Flash | Yes | No | No | No | Yes |
| Gemini 3.7 Flash | Yes | No | No | No | Yes |
| Gemini 3.8 Flash | Yes | No | No | No | Yes |
| Gemini 4 Argon | Yes | No | No | No | Yes |
| Gemini 4 Carbon | Yes | No | No | No | Yes |
| Gemini 4 Hydrogen | Yes | No | No | No | Yes |
| Gemini 4 Neon | Yes | No | No | No | Yes |
| GLM 5.3 | Yes | No | No | No | Yes |
| GPT-5 | Yes | No | No | No | Yes |
| GPT-5.1 | Yes | No | No | No | Yes |
| GPT-5.2 | Yes | Yes | No | No | Yes |
| GPT-5 Codex | Yes | No | No | No | Yes |
| GPT-5.2 Codex | Yes | No | No | No | Yes |
| GPT-5.3 Codex | Yes | Yes | No | No | Yes |
| GPT-5 Mini | Yes | No | No | No | Yes |

## Agentic Chat and other features (cont. 4)

| Model                       | GitLab Duo<br> Agentic Chat | Security Review Flow | Business Logic Security Scan | Recommend Reviewers Flow | All other agents |
|-----------------------------|-------------------------|----------------------|------------------------------|--------------------------|------------------|
| GPT-5.4 Mini | Yes | No | No | No | Yes |
| GPT-5.4 Nano | Yes | No | No | No | Yes |
| GPT-5.5[^model-subject-limited] | Yes | No | No | No | Yes |
| GPT-5.6 Sol[^model-subject-limited] | Yes | No | No | No | Yes |
| GPT-5.6 Terra[^model-subject-limited] | Yes | No | No | No | Yes |
| GPT-5.6 Luna[^model-subject-limited] | Yes | No | No | No | Yes |
| GPT-6 Astra[^model-subject-limited] | Yes | No | No | No | Yes |
| GPT-6 Sol[^model-subject-limited] | Yes | No | No | No | Yes |
| GPT-6 Luna[^model-subject-limited] | Yes | No | No | Yes | Yes |
| GPT-6.1 Sol[^model-subject-limited] | Yes | No | No | No | Yes |
| GPT-6.1 Terra[^model-subject-limited] | Yes | No | No | No | Yes |
| GPT-6.2 Astra[^model-subject-limited] | Yes | No | No | No | Yes |
| GPT-6.2 Sol[^model-subject-limited] | Yes | No | No | No | Yes |
| Kimi K3 | Yes | No | No | No | Yes |
| Kimi K3.1 Pro | Yes | No | No | No | Yes |
| MiniMax M3 | Yes | No | No | No | Yes |

[^model-subject-limited]: This model is subject to [limited vendor-side data retention](by-subject/gitlab/user/gitlab-user-gitlab-duo-data-usage.md).
[^mythos-availability]: Available only for top-level groups that GitLab has enabled.
    If this model is not listed for your group, it is not enabled.
    To request access, contact your GitLab account team.
    To set up the scan, see
    [business logic scanning](https://docs.gitlab.com/user/application_security/business_logic_scanning/_index.md).
