---
title: "Reasoning"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Reasoning."
relates_to: ["bifrost-providers-reasoning-2"]
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Reasoning.

> Cross-provider reference for reasoning and thinking capabilities in AI models

## Overview

Reasoning (also called "thinking" in some providers) allows AI models to show their step-by-step thought process before providing a final answer. This feature is available across multiple providers with different implementations.

<Info>
  Bifrost normalizes all provider-specific reasoning formats to a consistent OpenAI-compatible structure using `reasoning` in requests and `reasoning_details` in responses.
</Info>

***

## Provider Support Matrix

| Provider | Request Field | Response Field | Min Budget | Effort Levels | Streaming |
| - | - | - | - | - | - |
| OpenAI | `reasoning` | `reasoning_details` | None | `minimal`, `low`, `medium`, `high` | ✅ |
| Anthropic | `thinking` | Content blocks | **1024 tokens** | `enabled` only | ✅ |
| Bedrock (Anthropic) | `thinking` | Content blocks | **1024 tokens** | `enabled` only | ✅ |
| Gemini 2.5+ | `thinking_config` | `thought` parts | 1024 | Budget-only | ✅ |
| Gemini 3.0+ | `thinking_config` | `thought` parts | 1024 | `minimal`, `low`, `medium`, `high` + Budget | ✅ |

***

## Chat Completions API

<Tabs>
  <Tab title="JSON">
    ```json theme={null}
    {
      "model": "provider/model-name",
      "messages": [...],
      "reasoning": {
        "effort": "high",
        "max_tokens": 4096
      }
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    package main

    import (
    	"github.com/maximhq/bifrost"
    	"github.com/maximhq/bifrost/core/schemas"
    )

    chatReq := &schemas.BifrostChatRequest{
    	Provider: schemas.OpenAI,
    	Model:    "gpt-4o",
    	Input: []schemas.ChatMessage{
    		{
    			Role: schemas.ChatMessageRoleUser,
    			Content: &schemas.ChatMessageContent{
    				ContentStr: schemas.Ptr("Explain quantum computing"),
    			},
    		},
    	},
    	Params: &schemas.ChatParameters{
    		MaxCompletionTokens: schemas.Ptr(4096),
    		Reasoning: &schemas.ChatReasoning{
    			Effort:    schemas.Ptr("high"),
    			MaxTokens: schemas.Ptr(4096),
    		},
    	},
    }
    ```
  </Tab>
</Tabs>

## Responses API

<Tabs>
  <Tab title="JSON">
    ```json theme={null}
    {
      "model": "provider/model-name",
      "input": [...],
      "reasoning": {
        "effort": "high",
        "max_tokens": 4096,
        "summary": "detailed"
      }
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    package main

    import (
    	"github.com/maximhq/bifrost/core/schemas"
    )

    responsesReq := &schemas.BifrostResponsesRequest{
    	Provider: schemas.Anthropic,
    	Model:    "claude-3-5-sonnet-20241022",
    	Input: []schemas.ResponsesMessage{
    		{
    			Role: schemas.Ptr(schemas.ResponsesInputMessageRoleUser),
    			Content: &schemas.ResponsesMessageContent{
    				ContentStr: schemas.Ptr("Explain quantum computing"),
    			},
    		},
    	},
    	Params: &schemas.ResponsesParameters{
    		MaxOutputTokens: schemas.Ptr(4096),
    		Reasoning: &schemas.ResponsesParametersReasoning{
    			Effort:    schemas.Ptr("high"),
    			MaxTokens: schemas.Ptr(4096),
    			Summary:   schemas.Ptr("detailed"),
    		},
    	},
    }
    ```
  </Tab>
</Tabs>

<Note>
  Responses API supports both `effort` + `max_tokens` (like Chat Completions) and adds the optional `summary` parameter for output summarization.
</Note>

## Parameter Reference

#### Chat Completions API Parameters

| Parameter | Type | Description |
| - | - | - |
| `effort` | `string` | Reasoning intensity level |
| `max_tokens` | `int` | Maximum tokens for reasoning (budget) |

#### Responses API Parameters

| Parameter | Type | Description |
| - | - | - |
| `effort` | `string` | Reasoning intensity level |
| `max_tokens` | `int` | Maximum tokens for reasoning (budget) |
| `summary` | `string` | Summary level: `brief`, `detailed`, or `json` |

<Note>
  **Responses API** accepts the same `effort` and `max_tokens` parameters as Chat Completions, but adds an optional `summary` parameter for reasoning output summarization.
</Note>

***
