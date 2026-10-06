---
title: "Virtual Keys: Budget Overrides (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Virtual Keys: Budget Overrides (cont. 2)."
relates_to: ["bifrost-features-governance-virtual-keys", "bifrost-features-governance-virtual-keys-7", "bifrost-features-governance-virtual-keys-9"]
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Virtual Keys: Budget Overrides (cont. 2).

## Budget Overrides (cont. 2)

A PUT always replaces the existing override rather than adding to it, so re-sending an override with a new amount or mode is the way to change one. Remove it with a DELETE, which restores enforcement against the base `max_limit`:

```bash theme={null}
curl -X DELETE http://localhost:8080/api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override
```

Notes on behavior:

* The override never changes `max_limit`, `current_usage`, or the reset schedule — only the limit that usage is enforced against.
* `amount` must be greater than 0. In `cycles` mode, `cycles` must be greater than 0; in `forever` mode it must be omitted.
* A finite grant is anchored to the budget's current reset window, so remaining cycles are derived from that grant on every reset. Each node in a cluster computes the same count, and a config reload cannot hand back a cycle that was already spent.
* A cycles override clears itself once every granted window has closed; `DELETE` clears one at any time and cannot be undone.

For the full request and response schema, see [Set virtual key budget override](/api-reference/governance/set-virtual-key-budget-override) and [Remove virtual key budget override](/api-reference/governance/remove-virtual-key-budget-override) in the API Reference.

## Making Virtual Keys Mandatory

All governance-enabled requests must include the virtual key header:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-vk: sk-bf-*" \
  -d '{
    "model": "gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

By default governance is optional, meaning that if the virtual key header is not present, the request will be allowed but without any governance checks/routing. But you can make it mandatory by enforcing the virtual key header.

<Tabs group="enforce-governance-header">
  <Tab title="Web UI">
    1. Go to **Settings** → **Security**.
    2. Turn on **Enable Auth on Inference**. In OSS, this toggle is labeled **Enforce Virtual Keys on Inference**.
    3. Click **Save Changes**.

           <img src="https://mintcdn.com/bifrost/-ll7raT7Jrgl5uOS/media/ui-enable-auth-on-inference.png?fit=max&auto=format&n=-ll7raT7Jrgl5uOS&q=85&s=6631e6099ce94d173559adc903472717" alt="Enable Auth on Inference" width="2290" height="1366" data-path="media/ui-enable-auth-on-inference.png" />
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/config \
      -H "Content-Type: application/json" \
      -d '{
        "client_config": {
          "enforce_auth_on_inference": true
        }
      }'
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "client": {
        "enforce_auth_on_inference": true
      }
    }
    ```
  </Tab>
</Tabs>

In OSS, enabling this setting makes a valid virtual key mandatory for every inference request. Requests without one are rejected.
