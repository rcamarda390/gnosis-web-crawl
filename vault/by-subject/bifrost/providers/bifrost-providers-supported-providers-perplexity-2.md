---
title: "Perplexity: Perplexity-Specific Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/perplexity.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Perplexity: Perplexity-Specific Parameters."
relates_to: ["bifrost-providers-supported-providers-perplexity", "bifrost-providers-supported-providers-perplexity-3"]
---

# Perplexity

> Source: https://docs.getbifrost.ai/providers/supported-providers/perplexity.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Perplexity: Perplexity-Specific Parameters.

## Perplexity-Specific Parameters

Use `extra_params` (SDK) or pass directly in request body (Gateway) for Perplexity-specific search and configuration fields:

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "sonar",
        "messages": [{"role": "user", "content": "What is the latest news?"}],
        "search_mode": "web",
        "language_preference": "en",
        "return_images": true,
        "return_related_questions": true,
        "disable_search": false,
        "search_domain_filter": ["news.example.com"],
        "search_recency_filter": "week"
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
        Provider: schemas.Perplexity,
        Model:    "sonar",
        Input:    messages,
        Params: &schemas.ChatParameters{
            ExtraParams: map[string]interface{}{
                "search_mode": "web",
                "language_preference": "en",
                "return_images": true,
                "return_related_questions": true,
                "disable_search": false,
                "search_domain_filter": []string{"news.example.com"},
                "search_recency_filter": "week",
            },
        },
    })
    ```
  </Tab>
</Tabs>

#### Search Parameters

## Perplexity-Specific Parameters (cont. 1)

| Parameter | Type | Description |
| - | - | - |
| `search_mode` | string | Search mode: `"web"`, `"academic"`, `"news"`, etc. |
| `language_preference` | string | Language preference (e.g., `"en"`, `"fr"`) |
| `search_domain_filter` | string\[] | Restrict search to specific domains |
| `return_images` | boolean | Include images in search results |
| `return_related_questions` | boolean | Return related questions |
| `search_recency_filter` | string | Recency filter: `"hour"`, `"day"`, `"week"`, `"month"`, `"year"` |
| `search_after_date_filter` | string | Search results after date (ISO format) |
| `search_before_date_filter` | string | Search results before date (ISO format) |
| `last_updated_after_filter` | string | Content last updated after date |
| `last_updated_before_filter` | string | Content last updated before date |
| `disable_search` | boolean | Disable web search entirely |
| `enable_search_classifier` | boolean | Enable search classifier |
| `top_k` | integer | Top-k results to use |

#### Media Parameters

| Parameter | Type | Description |
| - | - | - |
| `web_search_options` | object\[] | Array of web search option configurations with user location support |
| `media_response.overrides.return_videos` | boolean | Return videos in results |
| `media_response.overrides.return_images` | boolean | Return images in results |

## Web Search Options

Configure detailed search behavior including location:

```json theme={null}
{
  "web_search_options": [
    {
      "search_context_size": "high",
      "user_location": {
        "latitude": 40.7128,
        "longitude": -74.0060,
        "city": "New York",
        "country": "US",
        "region": "NY"
      },
      "image_search_relevance_enhanced": true
    }
  ]
}
```

## Reasoning & Effort

### Parameter Mapping

* `reasoning.effort` → `reasoning_effort`
* Supported efforts: `"low"`, `"medium"`, `"high"`
* Special conversion: `"minimal"` → `"low"` (Perplexity normalizes to low/medium/high)
* `reasoning.max_tokens` is silently dropped (Perplexity doesn't support token budget control)

### Example

```json theme={null}
// Request
{"reasoning": {"effort": "high"}}

// Perplexity conversion
{"reasoning_effort": "high"}

// Special case: "minimal" effort
{"reasoning": {"effort": "minimal"}}
→ {"reasoning_effort": "low"}
```
