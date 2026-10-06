---
title: "Provider Setup: Provider Setup (continued 14)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Provider Setup (continued 14)."
relates_to: ["bifrost-deployment-guides-helm-providers", "bifrost-deployment-guides-helm-providers-7"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Provider Setup (continued 14).

## Provider Setup (continued 14)

        ```yaml theme={null}
        # vllm-values.yaml
        image:
          tag: "v1.4.11"

        bifrost:
          providers:
            vllm:
              keys:
                - name: "vllm-llama3-70b"
                  value: ""
                  weight: 1
                  models: ["llama-3-70b"]
                  vllm_key_config:
                    url: "http://vllm.default.svc.cluster.local:8000"
                    model_name: "meta-llama/Meta-Llama-3-70B-Instruct"
                - name: "vllm-mistral"
                  value: ""
                  weight: 1
                  models: ["mistral-7b"]
                  vllm_key_config:
                    url: "http://vllm-mistral.default.svc.cluster.local:8000"
                    model_name: "mistralai/Mistral-7B-Instruct-v0.3"
        ```

        ```bash theme={null}
        helm install bifrost bifrost/bifrost -f vllm-values.yaml
        ```
      </Tab>

      <Tab title="SGLang">
        ```yaml theme={null}
        # sgl-values.yaml
        image:
          tag: "v1.4.11"

        bifrost:
          providers:
            sgl:
              keys:
                - name: "sgl-main"
                  value: ""
                  weight: 1
                  models: ["*"]
                  sgl_key_config:
                    url: "http://sgl-router.default.svc.cluster.local:30000"
        ```

        ```bash theme={null}
        helm install bifrost bifrost/bifrost -f sgl-values.yaml
        ```
      </Tab>

      <Tab title="HuggingFace / Replicate">
        These providers use `aliases` to map logical model names to provider-specific IDs.

## Provider Setup (continued 15)

        ```yaml theme={null}
        bifrost:
          providers:
            huggingface:
              keys:
                - name: "hf-main"
                  value: "env.HF_API_KEY"
                  weight: 1
                  models: ["llama-3", "mixtral"]
                  aliases:
                    llama-3: "meta-llama/Meta-Llama-3-8B-Instruct"
                    mixtral: "mistralai/Mixtral-8x7B-Instruct-v0.1"

            replicate:
              keys:
                - name: "replicate-main"
                  value: "env.REPLICATE_API_KEY"
                  weight: 1
                  models: ["llama-3"]
                  aliases:
                    llama-3: "meta/meta-llama-3-70b-instruct"
                  replicate_key_config:
                    use_deployments_endpoint: false
        ```
      </Tab>
    </Tabs>
  </Tab>
</Tabs>

***

## Multi-Provider Example

Combine providers in a single values file:

```yaml theme={null}
# multi-provider-values.yaml
image:
  tag: "v1.4.11"

bifrost:
  providers:
    openai:
      keys:
        - name: "openai-primary"
          value: "env.OPENAI_API_KEY"
          weight: 2
          models: ["*"]
    anthropic:
      keys:
        - name: "anthropic-primary"
          value: "env.ANTHROPIC_API_KEY"
          weight: 1
          models: ["*"]
    groq:
      keys:
        - name: "groq-primary"
          value: "env.GROQ_API_KEY"
          weight: 1
          models: ["*"]

  providerSecrets:
    openai-key:
      existingSecret: "provider-keys"
      key: "openai"
      envVar: "OPENAI_API_KEY"
    anthropic-key:
      existingSecret: "provider-keys"
      key: "anthropic"
      envVar: "ANTHROPIC_API_KEY"
    groq-key:
      existingSecret: "provider-keys"
      key: "groq"
      envVar: "GROQ_API_KEY"

  plugins:
    logging:
      enabled: true
    governance:
      enabled: true
```

```bash theme={null}
# Create a single secret with all provider keys
kubectl create secret generic provider-keys \
  --from-literal=openai='sk-your-openai-key' \
  --from-literal=anthropic='sk-ant-your-anthropic-key' \
  --from-literal=groq='gsk_your-groq-key'

helm install bifrost bifrost/bifrost -f multi-provider-values.yaml
```

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
