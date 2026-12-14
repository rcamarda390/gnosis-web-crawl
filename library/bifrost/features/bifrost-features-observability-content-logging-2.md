---
title: "Content Logging: 2. Per virtual key: disable_content_logging on the key"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/content-logging.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Content Logging: 2. Per virtual key: disable_content_logging on the key."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-content-logging.md
  - by-subject/bifrost/features/bifrost-features-observability-content-logging-3.md
---

# Content Logging

> Source: https://docs.getbifrost.ai/features/observability/content-logging.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Content Logging: 2. Per virtual key: disable_content_logging on the key.

## 2. Per virtual key: disable_content_logging on the key

A virtual key can carry its own decision, set in the key's editor under Content logging, through POST/PUT /api/governance/virtual-keys, or in config.json:

```json theme={null}
{
  "governance": {
    "virtual_keys": [
      {
        "id": "vk-support-bot",
        "name": "support-bot",
        "value": "env.SUPPORT_BOT_VK",
        "disable_content_logging": true,
        "provider_configs": [{ "provider": "openai", "allowed_models": ["*"], "key_ids": ["*"] }]
      }
    ]
  }
}
```

The field is tri-state:

| Value | Log store | Observability connectors |
| - | - | - |
| omitted / null | Inherits client.disable_content_logging | Each connector's own flag |
| true | Content is not stored for this key's traffic, whatever the client setting says, unless an allowed x-bf-disable-content-logging: false header re-enables it for one request | Stripped from each connector's export the way that connector's own disable_content_logging strips it (BigQuery still writes params and tools) |
| false | Content is stored for this key's traffic even when the client setting is true | Unchanged: a key can never loosen a connector's own disable_content_logging |

The key's decision is admin configuration and needs no per-request override gate. client.retain_content_in_object_storage applies to a key-disabled request exactly as it does to a client-disabled one. On update, send null to clear the decision back to inherit; omitting the field leaves it unchanged.

A request scoped to a project that has its own decision follows the project instead of the key. See the next layer.

## 3. Per project: disable_content_logging on the project

Enterprise. A [project](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md) can carry its own decision for the requests scoped to it, set in the project's editor under Content logging, through POST/PUT /api/governance/projects, or in config.json:

```json theme={null}
{
  "governance": {
    "projects": [
      {
        "name": "incident-review",
        "access_rule": "union",
        "disable_content_logging": true
      }
    ]
  }
}
```

The field is tri-state. A value overrides the virtual key's decision in both directions:

| Value | Log store | Observability connectors |
| - | - | - |
| omitted / null | Inherits the virtual key's decision, or client.disable_content_logging when the key has none or the request carries no key | Whatever the virtual key decided |
| true | Content is not stored for the project's traffic, even when the virtual key turns content on, unless an allowed x-bf-disable-content-logging: false header re-enables it for one request | Stripped from each connector's export the way that connector's own disable_content_logging strips it (BigQuery still writes params and tools) |
| false | Content is stored for the project's traffic even when the virtual key or the client setting turns it off | A virtual key's stripping is lifted, and each connector follows its own disable_content_logging. A project can never loosen a connector's own flag |

The project's decision applies once the project admits the request: the caller is one of its members, or the project is open. Like the key's, it needs no per-request override gate, and client.retain_content_in_object_storage applies to a project-disabled request too. On update, send null to clear the decision back to inherit; omitting the field leaves it unchanged. See [Projects](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md) for how a request names a project.
