---
title: "AWS Bedrock: Selective Guardrail Evaluation (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Selective Guardrail Evaluation (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-7.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-9.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Selective Guardrail Evaluation (cont. 1).

## Selective Guardrail Evaluation (cont. 1)

Input tags (InvokeModel tagSuffix). Wrap the content to evaluate in <amazon-bedrock-guardrails-guardContent_{suffix}>...</amazon-bedrock-guardrails-guardContent_{suffix}> and set guardrailConfig.tagSuffix (or the native amazon-bedrock-guardrailConfig.tagSuffix field on /bedrock/model/{modelId}/invoke). When Bifrost serves the request through Converse, the tagged spans become guardContent blocks and tagSuffix is dropped, because Converse has no such field. When it serves the request through InvokeModel, guard markers are rendered as tags and amazon-bedrock-guardrailConfig is added to the body; if you set no tagSuffix, Bifrost draws a random one per request as AWS recommends.

On /bedrock/model/{modelId}/invoke and /invoke-with-response-stream, name the guardrail the AWS-native way with the X-Amzn-Bedrock-GuardrailIdentifier, X-Amzn-Bedrock-GuardrailVersion and X-Amzn-Bedrock-Trace request headers; Bifrost reads them into the same guardrail configuration. The reply reports the outcome the way InvokeModel does: amazon-bedrock-guardrailAction (INTERVENED or NONE) whenever a guardrail assessed the request, and amazon-bedrock-trace when the trace was enabled. On the streaming route both ride beside the last chunk. A guarded image cannot be expressed as an input tag, so on the InvokeModel path it is sent as an ordinary image. A tagSuffix outside AWS's 1 to 20 alphanumeric characters is rejected with a 400 on every path.

Markers and tags are Bedrock-specific. On a fallback to another provider the marked text is sent as ordinary text.

## Cache Control

Bifrost can also add the marker for clients that send none. Set
prompt_cache.auto_inject on the provider and the first cacheable block is marked
automatically, which Bedrock receives as a cachePoint. See
[Prompt caching](by-subject/bifrost/features/bifrost-features-prompt-caching.md).

Prompt caching is supported via cache control directives:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "bedrock/anthropic.claude-3-5-sonnet-20241022-v2:0",
>     "messages": [
>       {
>         "role": "user",
>         "content": [
>           {
>             "type": "text",
>             "text": "This context will be cached",
>             "cache_control": {"type": "ephemeral"}
>           }
>         ]
>       }
>     ],
>     "system": [
>       {
>         "type": "text",
>         "text": "You are a helpful assistant",
>         "cache_control": {"type": "ephemeral"}
>       }
>     ]
>   }'
> ```

## Cache Control (cont. 1)

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.Bedrock,
>     Model:    "anthropic.claude-3-5-sonnet-20241022-v2:0",
>     Input: []schemas.ChatMessage{
>         {
>             Role: schemas.ChatMessageRoleUser,
>             Content: &schemas.ChatMessageContent{
>                 ContentBlocks: []schemas.ChatContentBlock{
>                     {
>                         Text: schemas.Ptr("This context will be cached"),
>                         CacheControl: &schemas.CacheControl{
>                             Type: schemas.Ptr("ephemeral"),
>                         },
>                     },
>                 },
>             },
>         },
>     },
>     SystemMessages: []schemas.ChatMessage{
>         {
>             Role: schemas.ChatMessageRoleSystem,
>             Content: &schemas.ChatMessageContent{
>                 ContentBlocks: []schemas.ChatContentBlock{
>                     {
>                         Text: schemas.Ptr("You are a helpful assistant"),
>                         CacheControl: &schemas.CacheControl{
>                             Type: schemas.Ptr("ephemeral"),
>                         },
>                     },
>                 },
>             },
>         },
>     },
> })
> ```
