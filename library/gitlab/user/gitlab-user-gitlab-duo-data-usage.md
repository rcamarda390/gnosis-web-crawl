---
title: "GitLab Duo data usage"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/data_usage
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo data usage."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-data-usage-2.md
---

# GitLab Duo data usage

> Source: https://docs.gitlab.com/user/gitlab_duo/data_usage · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo data usage.

GitLab Duo uses generative AI to help increase your velocity and make you more productive. Each AI-native feature operates independently and is not required for other features to function.

GitLab uses the right large language models (LLMs) for specific tasks.
These LLMs are [Anthropic Claude](https://claude.com/product/overview),
[Fireworks AI-hosted Codestral](https://mistral.ai/news/codestral/),
[Gemini Enterprise Agent Platform models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/beginners-guide),
and [OpenAI models](https://platform.openai.com/docs/models).

## Progressive enhancement

GitLab Duo AI-native features are designed as a progressive enhancement to existing GitLab features across the DevSecOps platform. These features are designed to fail gracefully and should not prevent the core functionality of the underlying feature. You should note each feature is subject to its expected functionality as defined by the relevant [feature support policy](https://docs.gitlab.com/policy/development_stages_support.md).

## Stability and performance

GitLab Duo AI-native features are in a variety of [feature support levels](https://docs.gitlab.com/policy/development_stages_support.md#beta). Due to the nature of these features, there may be high demand for usage which may cause degraded performance or unexpected downtime of the feature. We have built these features to gracefully degrade and have controls in place to allow us to mitigate abuse or misuse. GitLab may disable beta and experimental features for any or all customers at any time at our discretion.

## Data privacy

GitLab Duo AI-native features are powered by generative AI models.
GitLab processes any personal data in accordance with the [GitLab Privacy Statement](https://about.gitlab.com/privacy/).

For a list of AI model sub-processors GitLab uses to provide these features,
see [third-party sub-processors](https://about.gitlab.com/privacy/subprocessors/#third-party-sub-processors).

## Data retention

### Model sub-processors

For GitLab Duo requests, GitLab has a zero data retention policy with Fireworks AI.
Fireworks AI discards model input and output data immediately after the output is
provided and does not store input and output data for abuse monitoring.
The exception to this policy is when prompt caching is turned on for
GitLab Duo Code Suggestions and GitLab Duo Agentic Chat.
For OpenAI models, you cannot turn off prompt caching.

Certain Anthropic and OpenAI models, including when hosted on Amazon Bedrock and
Gemini Enterprise Agent Platform, are subject to limited vendor-side data retention.
For more information about these models, see
[supported AI models for GitLab Duo Agent Platform](by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection.md).

### GitLab

GitLab Duo Chat and GitLab Duo Agent Platform retain chat and workflow history
to help you return quickly to previously discussed topics.
You can delete chats in the GitLab Duo Chat interface.
On GitLab.com, GitLab retains chat and workflow history for anti-abuse purposes.
GitLab does not otherwise retain input and output data unless customers provide consent
through a [GitLab Support ticket](https://about.gitlab.com/support/portal/).

When you enable expanded logging for GitLab Duo Agent Platform, GitLab retains trace data.
Logging information related to AI features is separate from any
zero data retention policy with GitLab AI model sub-processors.
For more information, see [GitLab log system](https://docs.gitlab.com/administration/logs/_index.md).

## Model training

GitLab does not train generative AI models.

All GitLab AI model sub-processors are restricted from using model input and output to train models.
These sub-processors are under data protection agreements with GitLab that prohibit the use of
customer content for their own purposes, except to perform their independent legal obligations.
