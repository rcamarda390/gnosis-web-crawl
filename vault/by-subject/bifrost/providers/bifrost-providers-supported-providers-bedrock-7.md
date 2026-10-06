---
title: "AWS Bedrock: Extra Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: Extra Parameters."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-6", "bifrost-providers-supported-providers-bedrock-8"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: Extra Parameters.

## Extra Parameters

Use `extra_params` (SDK) or pass directly in request body (Gateway) for Bedrock-specific fields:

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "bedrock/anthropic.claude-3-5-sonnet-20241022-v2:0",
        "messages": [{"role": "user", "content": "Hello"}],
        "guardrailConfig": {
          "guardrailIdentifier": "guardrail-id",
          "guardrailVersion": "1",
          "trace": "enabled"
        },
        "performanceConfig": {
          "latency": "optimized"
        }
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
        Provider: schemas.Bedrock,
        Model:    "anthropic.claude-3-5-sonnet-20241022-v2:0",
        Input:    messages,
        Params: &schemas.ChatParameters{
            ExtraParams: map[string]interface{}{
                "guardrailConfig": map[string]interface{}{
                    "guardrailIdentifier": "guardrail-id",
                    "guardrailVersion": "1",
                    "trace": "enabled",
                },
                "performanceConfig": map[string]interface{}{
                    "latency": "optimized",
                },
            },
        },
    })
    ```
  </Tab>
</Tabs>

**Available Extra Parameters:**

* `guardrailConfig` - Bedrock guardrail configuration with `guardrailIdentifier`, `guardrailVersion`, `trace`
* `performanceConfig` - Performance optimization with `latency` ("optimized" or "standard")
* `additionalModelRequestFieldPaths` - Pass-through for model-specific fields not in standard schema
* `promptVariables` - Variables for prompt templates (if using prompt caching)
* `requestMetadata` - Custom metadata for request tracking

## Cache Control

Bifrost can also add the marker for clients that send none. Set
`prompt_cache.auto_inject` on the provider and the first cacheable block is marked
automatically, which Bedrock receives as a `cachePoint`. See
[Prompt caching](/features/prompt-caching).

Prompt caching is supported via cache control directives:

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "bedrock/anthropic.claude-3-5-sonnet-20241022-v2:0",
        "messages": [
          {
            "role": "user",
            "content": [
              {
                "type": "text",
                "text": "This context will be cached",
                "cache_control": {"type": "ephemeral"}
              }
            ]
          }
        ],
        "system": [
          {
            "type": "text",
            "text": "You are a helpful assistant",
            "cache_control": {"type": "ephemeral"}
          }
        ]
      }'
    ```
  </Tab>
