---
title: "Provider Setup"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-2.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup.

> Configure LLM providers in the Bifrost Helm chart - API keys, cloud-native auth, and self-hosted endpoints

All providers are configured under bifrost.providers in your values file. Each provider entry contains a keys list where each key has a name, value, weight, and optional provider-specific config.

Two ways to supply credentials:

* Direct value - value: "sk-..." (fine for dev; avoid in production)
* Kubernetes Secret + env var - store the key in a Secret, inject as an env var, and reference it with value: "env.VAR_NAME"

The providerSecrets block handles the Secret → env var injection automatically:

```yaml theme={null}
bifrost:
  providers:
    openai:
      keys:
        - name: "primary"
          value: "env.OPENAI_API_KEY"   # resolved at runtime
          weight: 1

  providerSecrets:
    openai:
      existingSecret: "my-openai-secret"
      key: "api-key"
      envVar: "OPENAI_API_KEY"          # injected into the pod
```

Disabling a key - set enabled: false to keep a key configured but skip it during key selection. This is the same setting as the Enabled toggle on the provider's key list in the UI. New keys default to true; omitting enabled on a key that already exists keeps its stored value, so a toggle made in the UI survives restarts. Adding enabled: false to an existing key that never set it takes effect only when another field on that key changes in the same edit; otherwise turn the key off in the UI.

```yaml theme={null}
bifrost:
  providers:
    bedrock:
      keys:
        - name: "prod-account"
          weight: 1
          enabled: false        # configured, but never selected
          bedrock_key_config:
            region: "us-east-1"
```

## Provider Setup (continued 1)

> [tab] OpenAI
>
> ### OpenAI
>
> Supports multiple keys with weighted load balancing. The key with use_for_batch_api: true is eligible for the Batch API.
>
> Step 1 - Create secret
>
> ```bash theme={null}
> kubectl create secret generic openai-credentials \
>   --from-literal=api-key-1='sk-your-primary-key' \
>   --from-literal=api-key-2='sk-your-secondary-key' \
>   --from-literal=api-key-batch='sk-your-batch-key'
> ```
>
> Step 2 - Values file
>
> ```yaml theme={null}
> # openai-values.yaml
> image:
>   tag: "v1.4.11"
>
> bifrost:
>   providers:
>     openai:
>       keys:
>         - name: "openai-primary"
>           value: "env.OPENAI_KEY_1"
>           weight: 2               # 50% of traffic
>           models: ["*"]
>         - name: "openai-secondary"
>           value: "env.OPENAI_KEY_2"
>           weight: 1               # 25%
>           models: ["gpt-4o-mini"] # restrict to cheaper model
>         - name: "openai-batch"
>           value: "env.OPENAI_KEY_BATCH"
>           weight: 1               # 25%
>           models: ["*"]
>           use_for_batch_api: true
>
>   providerSecrets:
>     openai-key-1:
>       existingSecret: "openai-credentials"
>       key: "api-key-1"
>       envVar: "OPENAI_KEY_1"
>     openai-key-2:
>       existingSecret: "openai-credentials"
>       key: "api-key-2"
>       envVar: "OPENAI_KEY_2"
>     openai-key-batch:
>       existingSecret: "openai-credentials"
>       key: "api-key-batch"
>       envVar: "OPENAI_KEY_BATCH"
> ```
>
> Step 3 - Install
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost -f openai-values.yaml
> ```
>
> Optional - per-provider network config
>
> ```yaml theme={null}
> bifrost:
>   providers:
>     openai:
>       keys:
>         - name: "primary"
>           value: "env.OPENAI_KEY_1"
>           weight: 1
>       network_config:
>         default_request_timeout_in_seconds: 120
>         max_retries: 3
>         retry_backoff_initial_ms: 500
>         retry_backoff_max_ms: 5000
