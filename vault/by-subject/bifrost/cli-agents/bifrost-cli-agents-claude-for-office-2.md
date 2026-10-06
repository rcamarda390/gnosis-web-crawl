---
title: "Claude for Office: Using Other Providers (Azure, Vertex, Bedrock)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-for-office.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Claude for Office: Using Other Providers (Azure, Vertex, Bedrock)."
relates_to: ["bifrost-cli-agents-claude-for-office"]
---

# Claude for Office

> Source: https://docs.getbifrost.ai/cli-agents/claude-for-office.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Claude for Office: Using Other Providers (Azure, Vertex, Bedrock).

## Using Other Providers (Azure, Vertex, Bedrock)

By default, Claude for Office sends requests to the Anthropic API. To route requests through Azure, Vertex AI, or Amazon Bedrock instead, you have two options:

### Option 1: Set the Model Name Directly

In the Claude for Office model selector, enter the provider-specific model name or deployment name. Bifrost will automatically route the request to the correct provider based on the model identifier.

For example:

* **Azure**: Enter your Azure deployment name (e.g., `claude-opus-4-0`)
* **Vertex AI**: Enter the Vertex model ID (e.g., `claude-opus-4@20250514`)
* **Bedrock**: Enter the Bedrock model ID (e.g., `anthropic.claude-opus-4-0-20250514-v1:0`)

### Option 2: Use Routing Rules

If you prefer to keep the default model names in Claude for Office and control routing server-side, create a [routing rule](/providers/routing-rules) in Bifrost. This lets you route requests to any provider - with fallbacks - without changing anything in the add-in.

For example, you can create a rule that matches requests from Claude for Office (based on the `origin` header) and routes them to Azure with a Vertex AI fallback:

<img src="https://mintcdn.com/bifrost/qccFtAZDjXxwM_O1/media/cli/calude-for-office-rule.png?fit=max&auto=format&n=qccFtAZDjXxwM_O1&q=85&s=6e2ef1620756cb10e83b3d2aae0afe77" alt="Claude for Office routing rule" width="3086" height="3160" data-path="media/cli/calude-for-office-rule.png" />

This approach is ideal for organization-wide deployments where you want centralized control over which provider handles Claude for Office traffic.

## Using Virtual Keys

Bifrost [Virtual Keys](/features/governance/virtual-keys) can be used as the API key in Claude for Office. This lets you:

* Enforce per-user or per-team budgets and rate limits
* Control which models and providers each user can access
* Track usage and costs across your organization
* Rotate credentials without updating every user's add-in configuration

For organization-wide deployments, create separate virtual keys for each team or department to manage AI spend independently.

## Observability

All Claude for Office requests through Bifrost are logged. Monitor them at `http://localhost:8080/logs` - filter by provider, model, or search through conversation content to track usage patterns across your organization.

## Next Steps

* [Provider Configuration](/quickstart/gateway/provider-configuration) - Configure AI providers in Bifrost
* [Virtual Keys](/features/governance/virtual-keys) - Set up usage limits and access control
* [Built-in Observability](/features/observability/default) - Monitor all AI traffic

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
