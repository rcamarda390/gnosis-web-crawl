---
title: "Overview: Response Format"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Response Format."
relates_to: ["bifrost-providers-supported-providers-overview", "bifrost-providers-supported-providers-overview-3", "bifrost-providers-supported-providers-overview-5"]
---

# Overview

> Source: https://docs.getbifrost.ai/providers/supported-providers/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Response Format.

## Response Format

All providers return responses in the OpenAI-compatible format. Bifrost handles the translation between different provider-specific formats automatically.

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    # Same response format regardless of provider
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}]
      }'

    # Returns OpenAI-compatible format:
    {
      "id": "chatcmpl-123",
      "object": "chat.completion",
      "choices": [
        {
          "index": 0,
          "message": {
            "role": "assistant",
            "content": "Hello! How can I help you?"
          },
          "finish_reason": "stop"
        }
      ],
      "usage": {
        "prompt_tokens": 10,
        "completion_tokens": 9,
        "total_tokens": 19
      }
    }
    ```
  </Tab>

## Response Format (cont. 1)

  <Tab title="Go SDK">
    ```go theme={null}
    // Same response structure regardless of provider
    type BifrostChatResponse struct {
    	ID                string                     `json:"id"`
    	Choices           []BifrostResponseChoice    `json:"choices"`
    	Created           int                        `json:"created"`
    	Model             string                     `json:"model"`
    	Object            string                     `json:"object"`
    	ServiceTier       string                     `json:"service_tier"`
    	SystemFingerprint string                     `json:"system_fingerprint"`
    	Usage             *BifrostLLMUsage           `json:"usage"`
    	ExtraFields       BifrostResponseExtraFields `json:"extra_fields"`
    }

    // Works with any provider
    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
        Provider: schemas.OpenAI,    // or Anthropic, Bedrock, etc.
        Model:    "gpt-4o-mini",     // or "claude-3-sonnet", etc.
        Input:    messages,
    })
    // Response structure is always the same!
    ```
  </Tab>
</Tabs>

## Custom Providers

In addition to the built-in providers, Bifrost supports custom provider configurations. Custom providers allow you to create multiple instances of the same base provider with different configurations, request type restrictions, and access patterns. This is useful for environment-specific configurations, role-based access control, and feature testing.

**Learn more:** [Custom Providers](../custom-providers)

## Benefits

The consistent interface across providers enables:

* **Provider switching** without code modifications
* **Fallback configurations** for improved reliability
* **Load balancing** across multiple providers
* **OpenAI-compatible patterns** for all providers

## Provider Metadata

Provider information is included in the `extra_fields` section of each response, providing transparency into which provider handled the request and any provider-specific metadata.
