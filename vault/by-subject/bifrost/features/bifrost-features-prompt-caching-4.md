---
title: "Auto Prompt Caching: Configuration (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-caching.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Auto Prompt Caching: Configuration (cont. 2)."
relates_to: ["bifrost-features-prompt-caching", "bifrost-features-prompt-caching-3", "bifrost-features-prompt-caching-5"]
---

# Auto Prompt Caching

> Source: https://docs.getbifrost.ai/features/prompt-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Auto Prompt Caching: Configuration (cont. 2).

## Configuration (cont. 2)

    ```json theme={null}
    {
      "providers": {
        "bedrock": {
          "keys": [
            {
              "name": "bedrock-key-1",
              "models": ["*"],
              "weight": 1.0,
              "bedrock_key_config": {
                "access_key": "env.AWS_ACCESS_KEY_ID",
                "secret_key": "env.AWS_SECRET_ACCESS_KEY",
                "region": "us-east-1"
              }
            }
          ],
          "prompt_cache": {
            "auto_inject": true,
            "cache_control_injection_points": [
              { "location": "message", "role": "system" },
              { "location": "message", "index": -1 }
            ]
          }
        }
      }
    }
    ```

    <Note>
      `prompt_cache` is part of the provider's config hash. In the default split mode, a
      change to the block in `config.json` is synced into the config store on the next
      restart, while an unchanged block keeps whatever was last saved from the Web UI or API.
      With `source_of_truth: "config.json"` the file always wins. See
      [Source of Truth & Reconciliation](/deployment-guides/config-json/source-of-truth).

      The file path stores the block as written. Only the management API rejects an
      unsupported `ttl` or `role`, so keep the file within the values listed above.
    </Note>
  </Tab>

  <Tab title="Go SDK">
    Set `PromptCache` on the `ProviderConfig` your account returns from
    `GetConfigForProvider`:

## Configuration (cont. 3)

    ```go theme={null}
    func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
    	switch provider {
    	case schemas.Anthropic:
    		return &schemas.ProviderConfig{
    			NetworkConfig:            schemas.DefaultNetworkConfig,
    			ConcurrencyAndBufferSize: schemas.DefaultConcurrencyAndBufferSize,
    			PromptCache: &schemas.PromptCacheConfig{
    				AutoInject: true,
    				TTL:        new("1h"),
    			},
    		}, nil
    	}
    	return nil, fmt.Errorf("provider %s not configured", provider)
    }
    ```
  </Tab>
</Tabs>

***

## Injection points

`cache_control_injection_points` gives you precise control over which messages are
marked. It mirrors LiteLLM's setting of the same name, so an existing LiteLLM
configuration carries over directly.

Each point has three fields:

| Field | Type | Required | Description |
| - | - | - | - |
| `location` | string | No | What to target. Only `"message"` is supported today. Reserved so tools and system targets can be added later without changing the config shape. |
| `role` | string | No | Match messages with this role: `system`, `developer`, `user`, or `assistant`. |
| `index` | integer | No | Match the message at this position. Negative values count from the end, so `-1` is the last message. |

The matching rules:
