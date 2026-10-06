---
title: "Provider Setup: Provider Setup (continued 12)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Provider Setup (continued 12)."
relates_to: ["bifrost-deployment-guides-helm-providers", "bifrost-deployment-guides-helm-providers-6", "bifrost-deployment-guides-helm-providers-8"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Provider Setup (continued 12).

## Provider Setup (continued 12)

        ```yaml theme={null}
        bifrost:
          providers:
            cohere:
              keys:
                - name: "cohere-main"
                  value: "env.COHERE_API_KEY"
                  weight: 1
            perplexity:
              keys:
                - name: "perplexity-main"
                  value: "env.PERPLEXITY_API_KEY"
                  weight: 1
            xai:
              keys:
                - name: "xai-main"
                  value: "env.XAI_API_KEY"
                  weight: 1
            cerebras:
              keys:
                - name: "cerebras-main"
                  value: "env.CEREBRAS_API_KEY"
                  weight: 1
            deepseek:
              keys:
                - name: "deepseek-main"
                  value: "env.DEEPSEEK_API_KEY"
                  weight: 1
            openrouter:
              keys:
                - name: "openrouter-main"
                  value: "env.OPENROUTER_API_KEY"
                  weight: 1
            nebius:
              keys:
                - name: "nebius-main"
                  value: "env.NEBIUS_API_KEY"
                  weight: 1
        ```
      </Tab>
    </Tabs>

    **Install command (any of the above)**

    ```bash theme={null}
    helm install bifrost bifrost/bifrost \
      --set image.tag=v1.4.11 \
      -f provider-values.yaml
    ```
  </Tab>

  <Tab title="Self-Hosted">
    ### Self-Hosted Providers

    Self-hosted providers point to a URL you operate. No API key is typically required (`value: ""`).

## Provider Setup (continued 13)

    <Tabs>
      <Tab title="Ollama">
        ```yaml theme={null}
        # ollama-values.yaml
        image:
          tag: "v1.4.11"

        bifrost:
          providers:
            ollama:
              keys:
                - name: "ollama-local"
                  value: ""
                  weight: 1
                  models: ["*"]
                  ollama_key_config:
                    url: "http://ollama.default.svc.cluster.local:11434"
        ```

        ```bash theme={null}
        helm install bifrost bifrost/bifrost -f ollama-values.yaml
        ```

        Using an env var for the URL (useful across environments):

        ```bash theme={null}
        kubectl create secret generic ollama-config \
          --from-literal=url='http://ollama.default.svc.cluster.local:11434'
        ```

        ```yaml theme={null}
                  ollama_key_config:
                    url: "env.OLLAMA_URL"

          providerSecrets:
            ollama-url:
              existingSecret: "ollama-config"
              key: "url"
              envVar: "OLLAMA_URL"
        ```
      </Tab>

      <Tab title="vLLM">
        vLLM instances are model-specific - one key per served model.
