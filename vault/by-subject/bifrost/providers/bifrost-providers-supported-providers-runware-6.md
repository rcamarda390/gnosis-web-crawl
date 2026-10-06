---
title: "Runware: 6. Passthrough"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/runware.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Runware: 6. Passthrough."
relates_to: ["bifrost-providers-supported-providers-runware", "bifrost-providers-supported-providers-runware-5"]
---

# Runware

> Source: https://docs.getbifrost.ai/providers/supported-providers/runware.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Runware: 6. Passthrough.

## 6. Passthrough

The passthrough route forwards a **raw Runware task array** to `https://api.runware.ai/v1` and returns the untouched response, unlocking the task types Bifrost does not model natively - captioning, audio inference, model training and prompt enhancement. Bifrost still injects the provider key, strips client auth, and logs the call.

* **Endpoint:** `POST /runware_passthrough/v1`
* **Body:** a raw Runware task array (exactly what you would send to Runware directly)
* **Auth:** use your Bifrost key; Bifrost injects the real Runware key from its pool

<Note>
  For anything slower than quick image inference, submit with `deliveryMethod: "async"` and poll with a `getResponse` task. A synchronous task that outruns the connection window returns an upstream `504 failedTaskTimeout`. This is Runware's sync limit, not a passthrough error.
</Note>

```bash theme={null}
# Submit an async captioning task
curl -X POST http://localhost:8080/runware_passthrough/v1 \
  -H "Authorization: Bearer <your-bifrost-key>" \
  -H "Content-Type: application/json" \
  -d '[{
    "taskType": "caption",
    "taskUUID": "11111111-1111-1111-1111-111111111111",
    "deliveryMethod": "async",
    "model": "runware:150@2",
    "inputs": { "image": "https://im.runware.ai/.../input.jpg" },
    "includeCost": true
  }]'

# Poll with a getResponse task
curl -X POST http://localhost:8080/runware_passthrough/v1 \
  -H "Authorization: Bearer <your-bifrost-key>" \
  -H "Content-Type: application/json" \
  -d '[{ "taskType": "getResponse", "taskUUID": "11111111-1111-1111-1111-111111111111" }]'
```

***

## Setup & Configuration

Configure Runware as a provider.

<Tabs>
  <Tab title="Web UI">
    1. Navigate to **Models** > **Model Providers**. Look for **Runware** under **Configured Providers**. If it is missing, click on **Add New Provider** and select **Runware**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Paste your API key directly or use an environment variable (for example, `env.RUNWARE_API_KEY`).
    5. Set **Allowed Models** to **All Models** (default) or the specific model allowlist you want this key to serve.
    6. Save the provider configuration.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "runware": {
          "keys": [
            {
              "name": "runware-key-1",
              "value": "env.RUNWARE_API_KEY",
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
    case schemas.Runware:
    	return []schemas.Key{{
    		Name:   "runware-key-1",
    		Value:  *schemas.NewSecretVar("env.RUNWARE_API_KEY"),
    		Models: []string{"*"},
    		Weight: 1.0,
    	}}, nil
    ```
  </Tab>
</Tabs>

***

## Reference Links

* [Runware API Documentation](https://docs.runware.ai/)
* [Runware Model Explorer](https://my.runware.ai/models)
* [Runware Model Schemas](https://schemas.runware.ai/registry.json)
* [Bifrost Runware Provider Source](https://github.com/maximhq/bifrost/tree/main/core/providers/runware)

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
