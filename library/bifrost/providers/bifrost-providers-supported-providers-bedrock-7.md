---
title: "AWS Bedrock: Extra Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Extra Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-6.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-8.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Extra Parameters.

## Extra Parameters

Use extra_params (SDK) or pass directly in request body (Gateway) for Bedrock-specific fields:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "bedrock/anthropic.claude-3-5-sonnet-20241022-v2:0",
>     "messages": [{"role": "user", "content": "Hello"}],
>     "guardrailConfig": {
>       "guardrailIdentifier": "guardrail-id",
>       "guardrailVersion": "1",
>       "trace": "enabled"
>     },
>     "performanceConfig": {
>       "latency": "optimized"
>     }
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.Bedrock,
>     Model:    "anthropic.claude-3-5-sonnet-20241022-v2:0",
>     Input:    messages,
>     Params: &schemas.ChatParameters{
>         ExtraParams: map[string]interface{}{
>             "guardrailConfig": map[string]interface{}{
>                 "guardrailIdentifier": "guardrail-id",
>                 "guardrailVersion": "1",
>                 "trace": "enabled",
>             },
>             "performanceConfig": map[string]interface{}{
>                 "latency": "optimized",
>             },
>         },
>     },
> })
> ```

Available Extra Parameters:

* guardrailConfig - Bedrock guardrail configuration with guardrailIdentifier, guardrailVersion, trace, streamProcessingMode, and tagSuffix (see Selective guardrail evaluation)
* performanceConfig - Performance optimization with latency ("optimized" or "standard")
* additionalModelRequestFieldPaths - Pass-through for model-specific fields not in standard schema
* promptVariables - Variables for prompt templates (if using prompt caching)
* requestMetadata - Custom metadata for request tracking

## Selective Guardrail Evaluation

By default a guardrail evaluates the whole request: system prompt, conversation history, and any scaffolding an agent framework injects. AWS lets you scope evaluation to specific content in two ways, and Bifrost supports both and translates between them, so either form works whether the request is served upstream by Converse or by InvokeModel.

Guard markers (Converse guardContent). Mark a text or image block with guard_content on the Bifrost Responses or Chat Completions API, or send a native Converse guardContent block (text or image) on /bedrock/model/{modelId}/converse. Once any block is marked, AWS evaluates only the marked blocks. Qualifiers are forwarded verbatim. A guarded image must be inline png or jpeg bytes, which is all AWS assesses; any other format is rejected rather than silently left unguarded.

```bash theme={null}
curl -X POST http://localhost:8080/v1/responses \
  -H "Content-Type: application/json" \
  -d '{
    "model": "bedrock/anthropic.claude-3-5-sonnet-20241022-v2:0",
    "input": [
      {"role": "system", "content": [
        {"type": "input_text", "text": "You are a helpful assistant."}
      ]},
      {"role": "user", "content": [
        {"type": "input_text", "text": "London is the capital of the UK.", "guard_content": {"qualifiers": ["grounding_source"]}},
        {"type": "input_text", "text": "Some additional background information."},
        {"type": "input_text", "text": "What is the capital of the UK?", "guard_content": {"qualifiers": ["query"]}}
      ]}
    ],
    "guardrailConfig": {"guardrailIdentifier": "guardrail-id", "guardrailVersion": "1", "trace": "enabled"}
  }'
```
