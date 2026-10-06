---
title: "Provider Setup: Provider Setup (continued 10)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Provider Setup (continued 10)."
relates_to: ["bifrost-deployment-guides-helm-providers", "bifrost-deployment-guides-helm-providers-5", "bifrost-deployment-guides-helm-providers-7"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Provider Setup (continued 10).

## Provider Setup (continued 10)

        ```yaml theme={null}
        # vertex-wli-values.yaml
        image:
          tag: "v1.4.11"

        serviceAccount:
          annotations:
            iam.gke.io/gcp-service-account: "bifrost-sa@my-project.iam.gserviceaccount.com"

        bifrost:
          providers:
            vertex:
              keys:
                - name: "vertex-workload-identity"
                  value: ""
                  weight: 1
                  models: ["*"]
                  vertex_key_config:
                    project_id: "my-gcp-project"
                    region: "us-central1"
                    # auth_credentials intentionally omitted → ADC lookup
        ```

        ```bash theme={null}
        helm install bifrost bifrost/bifrost -f vertex-wli-values.yaml
        ```
      </Tab>
    </Tabs>
  </Tab>

  <Tab title="Groq / Mistral / Gemini / Others">
    ### Standard API-Key Providers

    These providers follow the same simple pattern - one or more keys with weights.

    <Tabs>
      <Tab title="Groq">
        ```bash theme={null}
        kubectl create secret generic groq-credentials \
          --from-literal=api-key='gsk_your_groq_api_key'
        ```

        ```yaml theme={null}
        bifrost:
          providers:
            groq:
              keys:
                - name: "groq-primary"
                  value: "env.GROQ_API_KEY"
                  weight: 1
                  models: ["*"]

          providerSecrets:
            groq-key:
              existingSecret: "groq-credentials"
              key: "api-key"
              envVar: "GROQ_API_KEY"
        ```
      </Tab>

      <Tab title="Gemini">
        ```bash theme={null}
        kubectl create secret generic gemini-credentials \
          --from-literal=api-key='your-gemini-api-key'
        ```

## Provider Setup (continued 11)

        ```yaml theme={null}
        bifrost:
          providers:
            gemini:
              keys:
                - name: "gemini-main"
                  value: "env.GEMINI_API_KEY"
                  weight: 1
                  models: ["*"]

          providerSecrets:
            gemini-key:
              existingSecret: "gemini-credentials"
              key: "api-key"
              envVar: "GEMINI_API_KEY"
        ```
      </Tab>

      <Tab title="Mistral">
        ```bash theme={null}
        kubectl create secret generic mistral-credentials \
          --from-literal=api-key='your-mistral-api-key'
        ```

        ```yaml theme={null}
        bifrost:
          providers:
            mistral:
              keys:
                - name: "mistral-main"
                  value: "env.MISTRAL_API_KEY"
                  weight: 1
                  models: ["*"]

          providerSecrets:
            mistral-key:
              existingSecret: "mistral-credentials"
              key: "api-key"
              envVar: "MISTRAL_API_KEY"
        ```
      </Tab>

      <Tab title="Cohere / Perplexity / xAI / Others">
        All standard API-key providers follow the same pattern. Replace the provider name and env var name accordingly:
