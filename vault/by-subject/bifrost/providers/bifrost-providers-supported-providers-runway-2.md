---
title: "Runway ML: Setup & Configuration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/runway.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Runway ML: Setup & Configuration."
relates_to: ["bifrost-providers-supported-providers-runway"]
---

# Runway ML

> Source: https://docs.getbifrost.ai/providers/supported-providers/runway.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Runway ML: Setup & Configuration.

## Setup & Configuration

Configure Runway as a provider.

<Tabs>
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/provider-dashboard-runway.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=3363147c186f2c4d8fc17935aeb7ba4c" alt="Runway ML provider dashboard" width="2048" height="1152" data-path="media/provider-dashboard-runway.png" />

    1. Navigate to **Models** > **Model Providers**. Look for **Runway ML** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Runway ML**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.RUNWAY_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "runway": {
          "keys": [
            {
              "name": "runway-key-1",
              "value": "env.RUNWAY_API_KEY",
              "models": [
                "*"
              ],
              "weight": 1.0
            }
          ]
        }
      }
    }
    ```
  </Tab>

  <Tab title="API">
    Refer to the API documentation for [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider).
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    case schemas.Runway:
        return []schemas.Key{{
            Name:   "runway-key-1",
            Value:  *schemas.NewSecretVar("env.RUNWAY_API_KEY"),
            Models: []string{"*"},
            Weight: 1.0,
        }}, nil
    ```
  </Tab>
</Tabs>

***

## Reference Links

* [Runway ML API Documentation](https://docs.dev.runwayml.com/)
* [Runway ML Models](https://runwayml.com/research/)

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
