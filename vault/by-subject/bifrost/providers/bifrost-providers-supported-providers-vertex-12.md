---
title: "Vertex AI: Three-Pass Model Discovery"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Vertex AI: Three-Pass Model Discovery."
relates_to: ["bifrost-providers-supported-providers-vertex", "bifrost-providers-supported-providers-vertex-11", "bifrost-providers-supported-providers-vertex-13"]
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Vertex AI: Three-Pass Model Discovery.

## Three-Pass Model Discovery

1. **First Pass - Custom Models from API Response**
   * Queries Vertex AI's List Models API
   * Returns only custom fine-tuned models deployed to your project
   * Custom models are identified by having deployment values that contain only digits
   * Example: `"deployment": "1234567890"`

2. **Second Pass - Non-Custom Models from Aliases**
   * Adds standard foundation models from your `aliases` configuration
   * Non-custom models have alphanumeric deployment values (e.g., `gemini-pro`, `claude-3-5-sonnet`)
   * Filters by the key-level `models` allowlist, if specified
   * Example: `"deployment": "gemini-2.0-flash"`

3. **Third Pass - Allowed Models Not in Aliases**
   * Adds models specified in `models` that weren't in the `aliases` map
   * Ensures all explicitly allowed models appear in the list
   * Uses the model name itself as the deployment value
   * Skips digit-only model IDs (reserved for custom models)

## Model Filtering Logic

* **If `models` is empty and no aliases are configured**: No models are returned
* **If `models` is empty but aliases are configured**: Only aliased models are returned
* **If `models` is `["*"]`**: All models from all three passes are included (unrestricted)
* **If `models` is non-empty**: Only models/aliases whose request names appear in `models` are included
* **Duplicate Prevention**: Each model ID is tracked to prevent duplicates across passes

## Model Name Formatting

Non-custom models from aliases and allowed models are automatically formatted for display:

* `gemini-pro` → "Gemini Pro"
* `claude-3-5-sonnet` → "Claude 3 5 Sonnet"
* `gemini_2_flash` → "Gemini 2 Flash"

Formatting uses title case and converts hyphens/underscores to spaces.

## Example Configuration

<Tabs>
  <Tab title="With Custom Models Only">
    ```json theme={null}
    {
      "aliases": {
        "my-gemini-ft": "1234567890",
        "my-claude-ft": "9876543210"
      },
      "vertex_key_config": {
        "project_id": "my-project",
        "region": "us-central1"
      }
    }
    ```

    This returns only your custom fine-tuned models from the API.
  </Tab>

  <Tab title="With Foundation Models">
    ```json theme={null}
    {
      "aliases": {
        "gemini-2.0-flash": "gemini-2.0-flash",
        "claude-3-5-sonnet": "claude-3-5-sonnet-v2@20241022"
      },
      "vertex_key_config": {
        "project_id": "my-project",
        "region": "us-central1"
      }
    }
    ```

    This returns both custom models AND foundation models from aliases.
  </Tab>

  <Tab title="With Allowed Models Filter">
    ```json theme={null}
    {
      "models": ["gemini-2.0-flash", "claude-3-5-sonnet"],
      "aliases": {
        "gemini-2.0-flash": "gemini-2.0-flash",
        "claude-3-5-sonnet": "claude-3-5-sonnet-v2@20241022",
        "gemini-1.5-pro": "gemini-1.5-pro"
      },
      "vertex_key_config": {
        "project_id": "my-project",
        "region": "us-central1"
      }
    }
    ```

    Only returns `gemini-2.0-flash` and `claude-3-5-sonnet`, excluding `gemini-1.5-pro`.
  </Tab>
</Tabs>

## Pagination

Model listing is paginated automatically. If more than 100 models exist, `next_page_token` will be present. Bifrost handles pagination internally.

***
