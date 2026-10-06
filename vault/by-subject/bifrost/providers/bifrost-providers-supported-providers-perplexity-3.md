---
title: "Perplexity: Response Conversion"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/perplexity.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Perplexity: Response Conversion."
relates_to: ["bifrost-providers-supported-providers-perplexity", "bifrost-providers-supported-providers-perplexity-2", "bifrost-providers-supported-providers-perplexity-4"]
---

# Perplexity

> Source: https://docs.getbifrost.ai/providers/supported-providers/perplexity.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Perplexity: Response Conversion.

## Response Conversion

### Search Results Inclusion

Perplexity responses include additional fields for search integration:

* `citations[]` - Source citations from search
* `search_results[]` - Full search results with metadata
* `videos[]` - Video results from search

These fields are preserved in the Bifrost response for client use.

### Usage Details

Extended usage tracking specific to Perplexity:

| Field | Source | Description |
| - | - | - |
| `completion_tokens_details.citation_tokens` | `usage.citation_tokens` | Tokens used for citations |
| `completion_tokens_details.num_search_queries` | `usage.num_search_queries` | Number of web search queries performed |
| `completion_tokens_details.reasoning_tokens` | `usage.reasoning_tokens` | Tokens consumed by reasoning process |
| `usage.cost` | `usage.cost` | Cost of the request |

### Example Response

```json theme={null}
{
  "id": "...",
  "choices": [...],
  "usage": {
    "prompt_tokens": 100,
    "completion_tokens": 150,
    "total_tokens": 250,
    "completion_tokens_details": {
      "citation_tokens": 25,
      "num_search_queries": 3,
      "reasoning_tokens": 40
    },
    "cost": { "prompt_cost": 0.001, "completion_cost": 0.002 }
  },
  "citations": ["https://example.com/article1", "https://example.com/article2"],
  "search_results": [
    {
      "title": "...",
      "url": "...",
      "snippet": "...",
      "date": "2025-01-15"
    }
  ],
  "videos": [
    {
      "title": "...",
      "url": "...",
      "duration": 300
    }
  ]
}
```

## Streaming

Perplexity uses OpenAI-compatible streaming format. Event sequence:

* `chat.completion.chunk` events with delta updates
* Standard OpenAI finish reason mapping

<Note>
  Streaming with web search may return search results in final chunks.
</Note>

***

## Caveats

<Accordion title="No Tool Support">
  **Severity**: High
  **Behavior**: Tool-related parameters are silently dropped
  **Impact**: Function calling not available
  **Code**: `chat.go:8-36`
</Accordion>

<Accordion title="Reasoning Effort Mapping">
  **Severity**: Medium
  **Behavior**: `"minimal"` effort is mapped to `"low"` (Perplexity only supports low/medium/high)
  **Impact**: Requested minimal effort becomes low effort
  **Code**: `chat.go:30-36`, `responses.go:25-30`
</Accordion>

<Accordion title="Reasoning Max Tokens Dropped">
  **Severity**: Low
  **Behavior**: `reasoning.max_tokens` is silently dropped
  **Impact**: No control over reasoning token budget
  **Code**: `chat.go:29-36`
</Accordion>

<Accordion title="Stop Sequences Not Supported">
  **Severity**: Low
  **Behavior**: `stop` parameter is silently dropped
  **Impact**: Stop sequences not enforced
  **Code**: `chat.go:8-36`
</Accordion>

***

## 2. Responses API

The Responses API is adapted for Perplexity by converting to the Chat Completions format internally and returning results in Responses format.
