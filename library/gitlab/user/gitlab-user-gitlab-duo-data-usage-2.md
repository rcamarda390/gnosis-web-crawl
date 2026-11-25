---
title: "GitLab Duo data usage: Telemetry"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/data_usage
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo data usage: Telemetry."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-data-usage.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-data-usage-3.md
---

# GitLab Duo data usage

> Source: https://docs.gitlab.com/user/gitlab_duo/data_usage · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo data usage: Telemetry.

## Telemetry

GitLab Duo collects aggregated or de-identified first-party usage data through a Snowplow collector. This usage data includes the following metrics:

- Number of unique users
- Number of unique instances
- Prompt and suffix lengths
- Model used
- Status code responses
- API response times
- Code Suggestions also collects:
  - Language the suggestion was in (for example, Python)
  - Editor being used (for example, VS Code)
  - Number of suggestions shown, accepted, rejected, or that had errors
  - Duration of time that a suggestion was shown

## GitLab Model Context Protocol server

The following information applies to [GitLab Model Context Protocol (MCP) server](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) usage in
GitLab Self-Managed instances.

GitLab does not transmit, store, retain, or process any data when the GitLab MCP server is used. All
communication occurs directly between the MCP client and the GitLab MCP server in your environment.

Repository data and metadata are not sent to GitLab.

You control which MCP clients connect to your instance. Each client's own privacy and data retention policies apply.

## Model accuracy and quality

Generative AI may produce unexpected results that may be:

- Low-quality
- Incoherent
- Incomplete
- Failed pipelines
- Insecure code
- Offensive or insensitive
- Out of date information

GitLab is actively iterating on all our AI-assisted capabilities to improve the quality of the generated content. We improve the quality through prompt engineering, evaluating new AI/ML models to power these features, and through novel heuristics built into these features directly.

## Secret detection and redaction

- [Introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/issues/632) in GitLab 17.9.

GitLab Duo includes [secret detection and redaction](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/blob/main/docs/developer/secret-redaction.md) during flow execution. Depending on the scenario, GitLab Duo automatically
detects and removes sensitive information like API keys, credentials, and tokens from your
code before processing it with large language models.

Your code goes through a pre-scan security workflow when using GitLab Duo:

1. Your code is scanned for sensitive information using Gitleaks.
1. Any detected secrets are automatically removed from the request.

Secret scanning runs in the following scenarios:

- Code completion context transformation (before the context is sent to AI)
- AI context transformation
- Workflow tool results
- Agentic Chat user input
- Git command logging
- CLI config logging

> [!note]
> Secret scanning does not occur when you interact with GitLab Duo Chat through the web interface.

### Exception: Secret false positive detection

[Secret false positive detection](https://docs.gitlab.com/user/application_security/vulnerabilities/secret_false_positive_detection.md) is an opt-in feature that sends information about the vulnerability, including code context surrounding detected secrets, to LLMs for analysis. This is a deliberate exception to the secret detection and redaction behavior.

Because this feature is opt-in, you must explicitly enable it at both the group and project level before any vulnerability data is sent to LLMs. Review your organization's data policies before enabling this feature.
