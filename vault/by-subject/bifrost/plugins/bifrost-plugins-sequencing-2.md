---
title: "Plugin Sequencing: Configuration"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/sequencing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugin Sequencing: Configuration."
relates_to: ["bifrost-plugins-sequencing", "bifrost-plugins-sequencing-3"]
---

# Plugin Sequencing

> Source: https://docs.getbifrost.ai/plugins/sequencing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugin Sequencing: Configuration.

## Configuration

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Navigate to the **Plugins** page in the sidebar

    2. Click the **Edit Plugin Sequence** button (appears when you have at least one custom plugin installed)

           <img src="https://mintcdn.com/bifrost/MOj63llDZcdbQcIf/media/plugin-ordering.png?fit=max&auto=format&n=MOj63llDZcdbQcIf&q=85&s=d16e3f244808e9aa0b34aa759c573029" alt="Plugin Sequence Editor" width="4032" height="3236" data-path="media/plugin-ordering.png" />

    3. **Drag** custom plugins above or below the **Built-in Plugins** block:
       * Plugins **above** the block get `pre_builtin` placement
       * Plugins **below** the block get `post_builtin` placement

    4. The order within each group is determined by position (top = lowest order value)

    5. Click **Save Sequence** to apply the changes

    <Note>
      If your `config.json` file has plugin sequence configured, it will take precedence over the sequence configured in the UI after restarting Bifrost.
    </Note>
  </Tab>

  <Tab title="API">
    Update a plugin's placement and order using the update endpoint:

    <Note>
      Setting `path` on a non-builtin plugin loads native code into the gateway process, so it
      requires an authenticated admin session even if [dashboard authentication](/quickstart/gateway/setting-up-auth)
      is otherwise disabled. A remote (`http`/`https`) `path` is only fetched if it resolves to a
      public address - loopback, private, and link-local destinations are refused.
    </Note>

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/plugins/my-plugin \
      -H "Content-Type: application/json" \
      -H "Authorization: Bearer <admin-session-token>" \
      -d '{
        "enabled": true,
        "path": "/path/to/my-plugin.so",
        "placement": "pre_builtin",
        "order": 0
      }'
    ```

    **Response:**

## Configuration (cont. 1)

    ```json theme={null}
    {
      "message": "Plugin updated successfully",
      "plugin": {
        "name": "my-plugin",
        "enabled": true,
        "isCustom": true,
        "path": "/path/to/my-plugin.so",
        "placement": "pre_builtin",
        "order": 0,
        "status": {
          "status": "active"
        }
      }
    }
    ```

    You can also set placement when creating a plugin:

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/plugins \
      -H "Content-Type: application/json" \
      -d '{
        "name": "my-plugin",
        "enabled": true,
        "path": "/path/to/my-plugin.so",
        "placement": "pre_builtin",
        "order": 0
      }'
    ```
  </Tab>

  <Tab title="config.json">
    Set `placement` and `order` on each plugin in the `plugins` array:

    ```json theme={null}
    {
      "plugins": [
        {
          "name": "auth-validator",
          "enabled": true,
          "path": "/plugins/auth-validator.so",
          "placement": "pre_builtin",
          "order": 0
        },
        {
          "name": "request-enricher",
          "enabled": true,
          "path": "/plugins/request-enricher.so",
          "placement": "pre_builtin",
          "order": 1
        },
        {
          "name": "response-logger",
          "enabled": true,
          "path": "/plugins/response-logger.so",
          "placement": "post_builtin",
          "order": 0
        }
      ]
    }
    ```

    | Field | Type | Required | Default | Description |
    | - | - | - | - | - |
    | `placement` | string | No | `post_builtin` | `"pre_builtin"` or `"post_builtin"`. Controls whether the plugin runs before or after built-in plugins. |
    | `order` | integer | No | `0` | Position within the placement group. Lower values execute earlier. |
  </Tab>
</Tabs>

***
