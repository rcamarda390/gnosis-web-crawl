---
title: "Webhooks: Managing Endpoints (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/webhooks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Webhooks: Managing Endpoints (cont. 2)."
relates_to: ["bifrost-features-webhooks", "bifrost-features-webhooks-3", "bifrost-features-webhooks-5"]
---

# Webhooks

> Source: https://docs.getbifrost.ai/features/webhooks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhooks: Managing Endpoints (cont. 2).

## Managing Endpoints (cont. 2)

    | Method | Path | Purpose |
    | - | - | - |
    | `GET` | `/api/webhooks` | List endpoints (supports search, event, and status filters). |
    | `POST` | `/api/webhooks` | Create an endpoint; returns the signing secret once. |
    | `GET` | `/api/webhooks/{id}` | Get one endpoint. |
    | `PUT` | `/api/webhooks/{id}` | Update an endpoint. The secret is immutable here. |
    | `DELETE` | `/api/webhooks/{id}` | Delete an endpoint. |
    | `POST` | `/api/webhooks/{id}/rotate-secret` | Rotate the signing secret; returns the new secret once. |
    | `POST` | `/api/webhooks/{id}/test` | Send a test delivery for a chosen event. |
    | `GET` | `/api/webhooks/{id}/deliveries` | List delivery history for the endpoint. |
    | `GET` | `/api/webhooks/deliveries` | Search delivery history across endpoints, with filters. |
    | `POST` | `/api/webhooks/deliveries/{id}/redeliver` | Re-queue a past delivery. |

    <Note>
      The secret is never returned again after creation or rotation, and cannot be set or changed through the create/update body. Rotating is the only way to change it.
    </Note>
  </Tab>

  <Tab title="config.json">
    Declare endpoints under the top-level `webhooks` array. They are synced into the database at startup and reconciled by `name`.

    ```json theme={null}
    {
      "webhooks": [
        {
          "name": "order-events",
          "url": "https://example.com/webhook",
          "events": ["async_job.completed", "async_job.failed"],
          "secret": "env.WEBHOOK_SIGNING_SECRET",
          "include_response": false
        }
      ]
    }
    ```

## Managing Endpoints (cont. 3)

    | Field | Type | Required | Description |
    | - | - | - | - |
    | `name` | string | Yes | Unique endpoint name; the reconcile key. |
    | `url` | string | Yes | Delivery URL. HTTPS required unless `allow_private_network` is set. |
    | `events` | array | Yes | Subscribed events: `async_job.completed`, `async_job.failed`. |
    | `secret` | string | No | Signing secret in `whsec_` format. Best supplied as an env reference (`env.MY_VAR`); generated when omitted. |
    | `headers` | object | No | Custom headers sent with every delivery. Values support `env.VAR` syntax and are encrypted at rest when `encryption_key` is configured. Reserved delivery headers cannot be overridden. |
    | `include_response` | boolean | No | Inline the job response into payloads (default `false`). |
    | `allow_private_network` | boolean | No | Permit private-network receivers and plain `http` (default `false`). |
    | `disabled` | boolean | No | Register the endpoint without delivering to it (default `false`). |

    <Note>
      `config.json` is the only place you can supply your own signing secret, and an `env.` reference is the recommended form. Prefer creating endpoints through the UI or API so the secret is generated for you.
    </Note>

    The global retention setting lives under `client`:

    ```json theme={null}
    {
      "client": {
        "webhook_config": {
          "delivery_history_retention_days": 30
        }
      }
    }
    ```
  </Tab>
</Tabs>

***

## Tuning Deliveries

Each endpoint exposes per-endpoint controls. All are optional and fall back to the defaults below.

| Field | Default | Description |
| - | - | - |
| `max_retries` | `4` | Retries after the first failed attempt. |
| `retry_backoff_initial_seconds` | `30` | Delay before the first retry; each further retry doubles it. |
| `retry_backoff_max_seconds` | `1800` | Cap on the per-retry delay. |
| `attempt_timeout_seconds` | `10` | End-to-end bound for a single delivery attempt. |
| `max_response_payload_kbs` | `256` | Cap for inlined response/error payloads when `include_response` is set. Oversized values are omitted and flagged with `response_omitted`/`error_omitted`. |
| `max_concurrent_deliveries` | `10` | Concurrent in-flight deliveries to this endpoint, per node. |

***
