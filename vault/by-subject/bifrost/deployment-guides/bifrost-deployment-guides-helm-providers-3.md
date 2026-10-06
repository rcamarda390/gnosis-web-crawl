---
title: "Provider Setup: Provider Setup (continued 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Provider Setup (continued 4)."
relates_to: ["bifrost-deployment-guides-helm-providers", "bifrost-deployment-guides-helm-providers-2", "bifrost-deployment-guides-helm-providers-4"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Provider Setup (continued 4).

## Provider Setup (continued 4)

        **Step 2 - Values file**

        ```bash theme={null}
        kubectl create secret generic azure-config \
          --from-literal=endpoint='https://your-resource.openai.azure.com'
        ```

        ```yaml theme={null}
        # azure-msi-values.yaml
        image:
          tag: "v1.4.11"

        serviceAccount:
          annotations:
            azure.workload.identity/client-id: "<MANAGED_IDENTITY_CLIENT_ID>"

        bifrost:
          providers:
            azure:
              keys:
                - name: "azure-workload-identity"
                  value: ""                          # empty = DefaultAzureCredential
                  weight: 1
                  models: ["gpt-4o"]
                  azure_key_config:
                    endpoint: "env.AZURE_ENDPOINT"
                    api_version: "2024-10-21"
                  aliases:
                    gpt-4o: "gpt-4o-prod"

          providerSecrets:
            azure-endpoint:
              existingSecret: "azure-config"
              key: "endpoint"
              envVar: "AZURE_ENDPOINT"
        ```

        **Step 3 - Install**

        ```bash theme={null}
        helm install bifrost bifrost/bifrost -f azure-msi-values.yaml
        ```
      </Tab>
    </Tabs>

    **Multi-region failover** (two deployments, different regions):

## Provider Setup (continued 5)

    ```yaml theme={null}
    bifrost:
      providers:
        azure:
          keys:
            - name: "eastus"
              value: "env.AZURE_KEY_EAST"
              weight: 1
              azure_key_config:
                endpoint: "env.AZURE_ENDPOINT_EAST"
                api_version: "2024-10-21"
              aliases:
                gpt-4o: "gpt-4o-eastus"
            - name: "westus"
              value: "env.AZURE_KEY_WEST"
              weight: 1
              azure_key_config:
                endpoint: "env.AZURE_ENDPOINT_WEST"
                api_version: "2024-10-21"
              aliases:
                gpt-4o: "gpt-4o-westus"
    ```
  </Tab>

  <Tab title="AWS Bedrock">
    ### AWS Bedrock

    Bedrock requires `bedrock_key_config` with at minimum a `region`. Three auth modes:

    <Tabs>
      <Tab title="Static Credentials">
        ```bash theme={null}
        kubectl create secret generic aws-credentials \
          --from-literal=access-key-id='AKIAIOSFODNN7EXAMPLE' \
          --from-literal=secret-access-key='wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'
        ```
