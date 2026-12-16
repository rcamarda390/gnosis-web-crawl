---
title: "Provider Configuration: Ignore provider-reported cost"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Ignore provider-reported cost."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-9.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-11.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Ignore provider-reported cost.

## Ignore provider-reported cost

Some OpenAI-compatible providers return their own usage.cost in the response. When that figure is above zero, Bifrost uses it as the request cost and skips its own pricing, so pricing overrides have no effect for that provider. A reported cost of zero falls through to catalog pricing and overrides. The figure isn't always USD. Cortecs, for example, reports credits, where 1 EUR is 1,000,000 credits, so a request that cost EUR 0.001067 shows up as \$1067 in logs and budgets.

Turn on ignore_provider_cost to discard that value. Bifrost then prices the request from model pricing and any [pricing overrides](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md), and logs, budgets and telemetry use that cost. The response returned to your client still carries the provider's usage.cost unchanged. If a model has neither catalog pricing nor an override, the model call itself gets no cost. A request can still log a cost and count toward budgets when it includes separately priced guardrail judge or routing-classification calls.

The Recalculate costs action in LLM Logs also honors this setting, so you can reprice requests that were logged before you turned it on.

> [tab] Using Web UI
>
> 1. Navigate to "Model Providers" → "Configurations" → {Provider} → "Provider level configuration" → "Pricing"
> 2. Toggle "Ignore Provider-Reported Cost" on
> 3. Save configuration

> [tab] Using API
>
> PUT /api/providers/{provider} replaces the provider's network and concurrency settings with what you send, so read the current config, set the flag, and send it back.
>
> ```bash theme={null}
> curl -s 'http://localhost:8080/api/providers/openai' \
>   | jq 'del(.name, .keys, .provider_status, .status, .description, .config_hash) | .ignore_provider_cost = true' \
>   | curl --location --request PUT 'http://localhost:8080/api/providers/openai' \
>       --header 'Content-Type: application/json' \
>       --data @-
> ```

## Ignore provider-reported cost (cont. 1)

> [tab] Using config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "openai": {
>       "keys": [
>         {
>           "name": "openai-key-1",
>           "value": "env.OPENAI_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ],
>       "ignore_provider_cost": true
>     }
>   }
> }
> ```

## Passthrough Extra Parameters

Enable passthrough mode for extra parameters. When enabled, any parameters in the extra_params field (or provider-specific extra parameter fields) will be merged directly into the request sent to the provider, bypassing Bifrost's parameter filtering.

```bash theme={null}
curl --location 'http://localhost:8080/v1/chat/completions' \
--header 'Content-Type: application/json' \
--header 'x-bf-passthrough-extra-params: true' \
--data '{
    "model": "openai/gpt-4o-mini",
    "messages": [
        {"role": "user", "content": "Hello!"}
    ],
    "extra_params": {
        "custom_param": "value",
        "another_param": 123,
        "nested_param": {
            "nested_key": "nested_value"
        }
    }
}'
```

When enabled, the extra parameters are merged into the JSON request body sent to the provider. This allows you to pass provider-specific parameters that Bifrost doesn't natively support.

> [!NOTE]
>
> * This feature only works for JSON requests, not multipart/form-data requests
> * Parameters already handled by Bifrost (like addWatermark, enhancePrompt) are not duplicated - they appear in their proper location
> * Nested parameters (e.g., parameters.custom_field) are merged recursively with existing nested structures
> * See [Supported Headers](by-subject/bifrost/providers/bifrost-providers-supported-headers.md) for a complete list of all Bifrost headers
