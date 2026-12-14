---
title: "Reasoning"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Reasoning."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-reasoning-2.md
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Reasoning.

> Cross-provider reference for reasoning and thinking capabilities in AI models

## Overview

Reasoning (also called "thinking" in some providers) allows AI models to show their step-by-step thought process before providing a final answer. This feature is available across multiple providers with different implementations.

> [!NOTE]
>
> Bifrost normalizes all provider-specific reasoning formats to a consistent OpenAI-compatible structure using reasoning in requests and reasoning_details in responses.

## Provider Support Matrix

| Provider | Request Field | Response Field | Min Budget | Effort Levels | Streaming |
| - | - | - | - | - | - |
| OpenAI | reasoning | reasoning_details | None | minimal, low, medium, high | ✅ |
| Anthropic | thinking | Content blocks | 1024 tokens | enabled only | ✅ |
| Bedrock (Anthropic) | thinking | Content blocks | 1024 tokens | enabled only | ✅ |
| Gemini 2.5+ | thinking_config | thought parts | 1024 | Budget-only | ✅ |
| Gemini 3.0+ | thinking_config | thought parts | 1024 | minimal, low, medium, high + Budget | ✅ |

## Chat Completions API

> [tab] JSON
>
> ```json theme={null}
> {
>   "model": "provider/model-name",
>   "messages": [...],
>   "reasoning": {
>     "effort": "high",
>     "max_tokens": 4096
>   }
> }
> ```

> [tab] Go SDK
>
> ```go theme={null}
> package main
>
> import (
> 	"github.com/maximhq/bifrost"
> 	"github.com/maximhq/bifrost/core/schemas"
> )
>
> chatReq := &schemas.BifrostChatRequest{
> 	Provider: schemas.OpenAI,
> 	Model:    "gpt-4o",
> 	Input: []schemas.ChatMessage{
> 		{
> 			Role: schemas.ChatMessageRoleUser,
> 			Content: &schemas.ChatMessageContent{
> 				ContentStr: schemas.Ptr("Explain quantum computing"),
> 			},
> 		},
> 	},
> 	Params: &schemas.ChatParameters{
> 		MaxCompletionTokens: schemas.Ptr(4096),
> 		Reasoning: &schemas.ChatReasoning{
> 			Effort:    schemas.Ptr("high"),
> 			MaxTokens: schemas.Ptr(4096),
> 		},
> 	},
> }
> ```

## Responses API

> [tab] JSON
>
> ```json theme={null}
> {
>   "model": "provider/model-name",
>   "input": [...],
>   "reasoning": {
>     "effort": "high",
>     "max_tokens": 4096,
>     "summary": "detailed"
>   }
> }
> ```

> [tab] Go SDK
>
> ```go theme={null}
> package main
>
> import (
> 	"github.com/maximhq/bifrost/core/schemas"
> )
>
> responsesReq := &schemas.BifrostResponsesRequest{
> 	Provider: schemas.Anthropic,
> 	Model:    "claude-3-5-sonnet-20241022",
> 	Input: []schemas.ResponsesMessage{
> 		{
> 			Role: schemas.Ptr(schemas.ResponsesInputMessageRoleUser),
> 			Content: &schemas.ResponsesMessageContent{
> 				ContentStr: schemas.Ptr("Explain quantum computing"),
> 			},
> 		},
> 	},
> 	Params: &schemas.ResponsesParameters{
> 		MaxOutputTokens: schemas.Ptr(4096),
> 		Reasoning: &schemas.ResponsesParametersReasoning{
> 			Effort:    schemas.Ptr("high"),
> 			MaxTokens: schemas.Ptr(4096),
> 			Summary:   schemas.Ptr("detailed"),
> 		},
> 	},
> }
> ```

> [!NOTE]
>
> Responses API supports both effort + max_tokens (like Chat Completions) and adds the optional summary parameter for output summarization.
