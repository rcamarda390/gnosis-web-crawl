---
title: "Virtual Keys: Key Expiry"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Virtual Keys: Key Expiry."
relates_to: ["bifrost-features-governance-virtual-keys", "bifrost-features-governance-virtual-keys-8", "bifrost-features-governance-virtual-keys-10"]
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Virtual Keys: Key Expiry.

## Key Expiry

Virtual keys can optionally carry an expiry timestamp. Once the expiry passes, requests using the key are rejected with a `403` and the reason `Virtual key has expired` — the key is not deleted or deactivated, so it stays visible for auditing and can be restored at any time.

* **No expiry by default** — keys without `expires_at` never expire.
* **Fail closed** — both LLM inference and MCP tool execution are blocked once the key expires.
* **Inactive wins** — a key that is both inactive and expired is rejected as inactive.
* **Restore anytime** — extend the expiry to a future timestamp or clear it; access resumes immediately.

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Go to **Virtual Keys** and create or edit a key
    2. In the **Expiry** section, pick **Never**, a preset (**30 min**, **1 hour**, **24 hours**, **7 days**), or choose a custom date and time from the calendar

           <img src="https://mintcdn.com/bifrost/6nZqlee9NE3mBBjD/media/ui-virtual-key-expiry.png?fit=max&auto=format&n=6nZqlee9NE3mBBjD&q=85&s=67078e7ac5ca200f904906ecd65fccb8" alt="Virtual Key Expiry Picker" width="3492" height="2366" data-path="media/ui-virtual-key-expiry.png" />

    Expired keys show an **Expired** badge in the virtual keys table.
  </Tab>

  <Tab title="API">
    **Create with expiry:**

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/governance/virtual-keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "Contractor API Key",
        "provider_configs": [
          {
            "provider": "openai",
            "allowed_models": ["gpt-4o-mini"],
            "key_ids": ["*"]
          }
        ],
        "expires_at": "2026-08-01T00:00:00Z"
      }'
    ```

    **Set or extend expiry on an existing key:**

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id} \
      -H "Content-Type: application/json" \
      -d '{"expires_at": "2026-09-01T00:00:00Z"}'
    ```

## Key Expiry (cont. 1)

    **Clear expiry (key never expires again):**

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id} \
      -H "Content-Type: application/json" \
      -d '{"expires_at": ""}'
    ```

    Timestamps must be RFC3339 and in the future; otherwise the API returns `400`. On update, omitting `expires_at` leaves the current expiry unchanged.

    **Expired key rejection:**

    ```json theme={null}
    {
      "type": "access_blocked",
      "status_code": 403,
      "error": {
        "message": "virtual key has expired"
      }
    }
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "governance": {
        "virtual_keys": [
          {
            "id": "vk-contractor",
            "name": "Contractor API Key",
            "value": "sk-bf-*",
            "provider_configs": [
              {
                "provider": "openai",
                "allowed_models": ["gpt-4o-mini"],
                "key_ids": ["*"]
              }
            ],
            "expires_at": "2026-08-01T00:00:00Z"
          }
        ]
      }
    }
    ```

    <Note>
      For config-managed virtual keys the file is the source of truth: removing `expires_at` from the file clears the expiry on the next sync.
    </Note>
  </Tab>
</Tabs>
