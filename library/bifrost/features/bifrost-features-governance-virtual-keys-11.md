---
title: "Virtual Keys: Making Virtual Keys Mandatory"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys: Making Virtual Keys Mandatory."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-10.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-12.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys: Making Virtual Keys Mandatory.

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

> [tab] Web UI
>
> 1. Go to Settings → Security.
> 2. Turn on Enable Auth on Inference. In OSS, this toggle is labeled Enforce Virtual Keys on Inference.
> 3. Click Save Changes.
>
>    Enable Auth on Inference

> [tab] API
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "client_config": {
>       "enforce_auth_on_inference": true
>     }
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "enforce_auth_on_inference": true
>   }
> }
> ```

In OSS, enabling this setting makes a valid virtual key mandatory for every inference request. Requests without one are rejected.

## Key Expiry

Virtual keys can optionally carry an expiry timestamp. Once the expiry passes, requests using the key are rejected with a 403 and the reason Virtual key has expired. By default the key is not deleted or deactivated, so it stays visible for auditing and can be restored at any time.

* No expiry by default — keys without expires_at never expire.
* Fail closed — both LLM inference and MCP tool execution are blocked once the key expires.
* Inactive wins — a key that is both inactive and expired is rejected as inactive.
* Restore anytime — extend the expiry to a future timestamp or clear it; access resumes immediately.
* Delete after expire (optional) — a cleanup job that runs once a day removes expired keys. Turn it on for the whole workspace under Settings → Security → Delete Expired Virtual Keys (config.json: client.delete_expired_virtual_keys, default false), or per key with the Delete after expire switch (API: delete_after_expire). A key with no value of its own follows the workspace setting; true or false on the key wins over it. Each run that deletes at least one key posts a notification listing the removed keys; runs that find nothing stay silent. The per-key value needs an expiry: setting it without one returns 400, and clearing the expiry resets the key to inherit.

> [tab] Web UI
>
> 1. Go to Virtual Keys and create or edit a key
> 2. In the Expiry section, pick Never, a preset (30 min, 1 hour, 24 hours, 7 days), or choose a custom date and time from the calendar
> 3. Optionally flip Delete after expire. The switch starts at the workspace setting from Settings → Security; leave it there to follow that setting, or flip it to decide for this key
>
>    Virtual Key Expiry Picker
>
> Expired keys show an Expired badge in the virtual keys table, with auto-delete appended when the key will be cleaned up, whether by its own setting or the workspace default.
