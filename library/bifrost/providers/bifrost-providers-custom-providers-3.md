---
title: "Custom Providers: How to Configure (cont. 4)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-providers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Providers: How to Configure (cont. 4)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-providers.md
  - by-subject/bifrost/providers/bifrost-providers-custom-providers-2.md
  - by-subject/bifrost/providers/bifrost-providers-custom-providers-4.md
---

# Custom Providers

> Source: https://docs.getbifrost.ai/providers/custom-providers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Providers: How to Configure (cont. 4).

## How to Configure (cont. 4)

>                 MaxRetries:                     1,
>                 RetryBackoffInitial:            100 * time.Millisecond,
>                 RetryBackoffMax:                2 * time.Second,
>             },
>             ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
>                 Concurrency: 3,
>                 BufferSize:  10,
>             },
>             CustomProviderConfig: &schemas.CustomProviderConfig{
>                 BaseProviderType: schemas.OpenAI, // Use OpenAI protocol
>                 AllowedRequests: &schemas.AllowedRequests{
>                     TextCompletion:       false,
>                     TextCompletionStream: false,
>                     ChatCompletion:       true,  // Enable chat completion
>                     ChatCompletionStream: true,  // Enable streaming
>                     Responses:            false,
>                     ResponsesStream:      false,
>                     Embedding:            false,
>                     Speech:               false,
>                     SpeechStream:         false,
>                     Transcription:        false,
>                     TranscriptionStream:  false,
>                 },
>                 RequestPathOverrides: map[schemas.RequestType]string{
>                     schemas.ChatCompletionRequest:       "/v1/chat/completions",
>                     schemas.ChatCompletionStreamRequest: "/v1/chat/completions",
>                 },
>             },
>         }, nil
>     }
>     return nil, fmt.Errorf("provider %s not supported", provider)
> }
>
> ```

## Allowed Request Types

Control which operations your custom provider can perform. The behavior is:

* If allowed_requests is not specified: All operations are allowed by default
* If allowed_requests is specified: Only the fields set to true are allowed, all others default to false

Available operations:

* text_completion: Legacy text completion requests
* text_completion_stream: Streaming text completion requests
* chat_completion: Standard chat completion requests
* chat_completion_stream: Streaming chat responses
* responses: Standard responses requests
* responses_stream: Streaming responses requests
* embedding: Text embedding generation
* speech: Text-to-speech conversion
* speech_stream: Streaming text-to-speech
* transcription: Speech-to-text conversion
* transcription_stream: Streaming speech-to-text
* rerank: Document reranking via /v1/rerank (OpenAI-compatible base only)
* decisions: Decision requests via /v1/decisions. A typesafe or openai base forwards every model to its upstream's decisions endpoint, and the upstream rejects a model it does not serve; set decisions: false here for an upstream that has no such endpoint. A gemini base forwards Gemini Decision models (gemini-decision-*) to /v1beta/decisions. Its other models, and every model on other bases, return unsupported_operation, or are emulated through the Responses API when convert_decision_to_responses is on. Leave that setting off if a custom provider serves decisions natively: the model catalog has no entries for custom providers, so with it on a decision model under an unrecognized name is diverted away from its native endpoint ([why](by-subject/bifrost/features/bifrost-features-compat-plugin.md)). See [Self-Hosted Decision Models](by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md) for Laya and Nimble

## Base Provider Types

Custom providers can be built on these supported providers:

* openai - OpenAI API
* anthropic - Anthropic Claude
* bedrock - AWS Bedrock
* cohere - Cohere
* gemini - Gemini
* replicate - Replicate
* typesafe - TypeSafe (decisions and model listing only; see [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md))
