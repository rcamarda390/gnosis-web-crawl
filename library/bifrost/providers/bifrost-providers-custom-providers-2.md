---
title: "Custom Providers: How to Configure (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-providers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Providers: How to Configure (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-providers.md
  - by-subject/bifrost/providers/bifrost-providers-custom-providers-3.md
---

# Custom Providers

> Source: https://docs.getbifrost.ai/providers/custom-providers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Providers: How to Configure (cont. 2).

## How to Configure (cont. 2)

> [tab] Using config.json
>
> ```json theme={null}
> {
>     "providers": {
>         "openai-custom": {
>             "keys": [
>                 {
>                     "name": "openai-custom-key-1",
>                     "value": "env.OPENAI_API_KEY",
>                     "models": ["*"],
>                     "weight": 1.0
>                 }
>             ],
>             "custom_provider_config": {
>                 "base_provider_type": "openai",
>                 "allowed_requests": {
>                     "list_models": false,
>                     "text_completion": false,
>                     "text_completion_stream": false,
>                     "chat_completion": true,
>                     "chat_completion_stream": true,
>                     "responses": false,
>                     "responses_stream": false,
>                     "embedding": false,
>                     "speech": false,
>                     "speech_stream": false,
>                     "transcription": false,
>                     "transcription_stream": false
>                 },
>                 "request_path_overrides": {
>                     "chat_completion": "/v1/chat/completions"
>                 }
>             }
>         }
>     }
> }
> ```

## How to Configure (cont. 3)

> [tab] Go SDK
>
> Create a custom provider using the Go SDK by implementing the Account interface with custom provider configuration:
>
> ```go theme={null}
> package main
>
> import (
>     "context"
>     "fmt"
>     "os"
>     "time"
>
>     "github.com/maximhq/bifrost/core/schemas"
> )
>
> // Define custom provider name
> const ProviderOpenAICustom = schemas.ModelProvider("openai-custom")
>
> type MyAccount struct{}
>
> func (a *MyAccount) GetConfiguredProviders() ([]schemas.ModelProvider, error) {
>     return []schemas.ModelProvider{
>         schemas.OpenAI,
>         ProviderOpenAICustom, // Include your custom provider
>     }, nil
> }
>
> func (a *MyAccount) GetKeysForProvider(ctx context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
>     switch provider {
>     case schemas.OpenAI:
> return []schemas.Key{{
>             Value:  os.Getenv("OPENAI_API_KEY"),
>             Models: []string{},
>             Weight: 1.0,
>         }}, nil
>     case ProviderOpenAICustom:
> return []schemas.Key{{
>             Value:  os.Getenv("OPENAI_CUSTOM_API_KEY"), // API key for OpenAI-compatible endpoint
>             Models: []string{},
>             Weight: 1.0,
>         }}, nil
>     }
>     return nil, fmt.Errorf("provider %s not supported", provider)
> }
>
> func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
>     switch provider {
>     case schemas.OpenAI:
>         return &schemas.ProviderConfig{
>             NetworkConfig:            schemas.DefaultNetworkConfig,
>             ConcurrencyAndBufferSize: schemas.DefaultConcurrencyAndBufferSize,
>         }, nil
>     case ProviderOpenAICustom:
>         return &schemas.ProviderConfig{
>             NetworkConfig: schemas.NetworkConfig{
>                 BaseURL:                        "https://your-openai-compatible-endpoint.com", // Custom base URL
>                 DefaultRequestTimeoutInSeconds: 60,
