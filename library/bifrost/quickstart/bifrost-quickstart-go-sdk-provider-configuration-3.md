---
title: "Provider Configuration: Custom Concurrency and Buffer Size"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Custom Concurrency and Buffer Size."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration-2.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration-4.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Custom Concurrency and Buffer Size.

## Custom Concurrency and Buffer Size

Fine-tune performance by adjusting worker concurrency and queue sizes per provider (defaults are 1000 workers and 5000 queue size). This example gives OpenAI higher limits (100 workers, 500 queue) for high throughput, while Anthropic gets conservative limits to respect their rate limits.

```go theme={null}
func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
    switch provider {
    case schemas.OpenAI:
        return &schemas.ProviderConfig{
            NetworkConfig: schemas.DefaultNetworkConfig,
            ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
                MaxConcurrency: 100, // Max number of concurrent requests (no of workers)
                BufferSize:     500, // Max number of requests in the buffer (queue size)
            },
        }, nil
    case schemas.Anthropic:
        return &schemas.ProviderConfig{
            NetworkConfig: schemas.DefaultNetworkConfig,
            ConcurrencyAndBufferSize: schemas.ConcurrencyAndBufferSize{
                MaxConcurrency: 25,
                BufferSize:     100,
            },
        }, nil
    }
    return nil, fmt.Errorf("provider %s not supported", provider)
}
```

## Custom Headers

Bifrost supports two ways to add custom headers to provider requests: static headers configured at the provider level, and dynamic headers passed per-request via context.

#### Static Headers (Provider Level)

Configure headers that are automatically included in every request to a specific provider using NetworkConfig.ExtraHeaders:

```go theme={null}
func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
	switch provider {
	case schemas.OpenAI:
		return &schemas.ProviderConfig{
			NetworkConfig: schemas.NetworkConfig{
				ExtraHeaders: map[string]string{
					"x-custom-org":   "my-organization",
					"x-environment":  "production",
				},
			},
			ConcurrencyAndBufferSize: schemas.DefaultConcurrencyAndBufferSize,
		}, nil
	}
	return nil, fmt.Errorf("provider %s not supported", provider)
}
```

#### Dynamic Headers (Per Request)

Send custom headers with individual requests by adding them to the request context. Headers are automatically propagated to the provider:

```go theme={null}
import (
    "context"
    "github.com/maximhq/bifrost/core/schemas"
)

func makeRequestWithCustomHeaders() {
    // Create base context
    ctx := context.Background()

    // Add custom headers using BifrostContextKeyExtraHeaders
    extraHeaders := map[string][]string{
        "user-id":         {"user-123"},
        "session-id":      {"session-abc"},
        "custom-metadata": {"value1", "value2"}, // Multiple values supported
    }
    ctx = context.WithValue(ctx, schemas.BifrostContextKeyExtraHeaders, extraHeaders)

    // Make request with custom headers
    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
        Provider: schemas.OpenAI,
        Model:    "gpt-4o-mini",
        Input:    messages,
    })
    if err != nil {
        // Handle error
    }
}
```

How it works:
