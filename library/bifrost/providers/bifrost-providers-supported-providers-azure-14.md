---
title: "Azure: 13. GPT Live"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: 13. GPT Live."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-13.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: 13. GPT Live.

## 13. GPT Live

Azure serves [GPT-Live](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/gpt-live) on OpenAI's wire protocol, so a session's events, delegation, billing and log row are the same as on OpenAI. Open the session on /v1/live/sessions (a WebSocket, or a POST with an SDP offer for WebRTC) with the azure/ prefix on the voice model:

```json theme={null}
{
  "type": "session.start",
  "session": {
    "model": "azure/gpt-live-1",
    "delegation": { "type": "responses", "responses": { "model": "gpt-5.5" } }
  }
}
```

A voice model without a prefix runs on Azure when the request comes from the Azure OpenAI SDK, and on OpenAI otherwise on /openai/v1/live/sessions, the same provider the session's attach and content routes default to.

Bifrost connects to {endpoint}/openai/v1/live/sessions with the key's API key or Entra ID token. Both session.model and delegation.responses.model are deployment names on Azure, and Bifrost maps each through the key's aliases. Azure runs the backend on the voice deployment's resource, so one key must serve both models, and the key's endpoint is used even when an alias sets its own.

* Sidebands: /v1/live/sessions/{session_id}/attach and /openai/v1/live/sessions/{session_id}/attach take ?provider=azure or the x-model-provider: azure header, and the Azure OpenAI SDK's user agent selects Azure too. Without any of these, the route uses OpenAI when OpenAI is configured.
* Browser permissions: Azure rejects session.client on WebRTC create, so Bifrost drops it upstream and applies allowed_client_events and allowed_server_events itself on the browser's data channel. A browser event outside the list gets OpenAI's event_not_allowed error and never reaches Azure. Sidebands are not restricted.
* Recordings: /v1/live/sessions/{session_id}/content answers 400 unsupported_operation. Azure does not store GPT-Live sessions yet and rejects session.store.
* Pricing overrides match the deployment name Bifrost sends, not the alias.

## Configuration

HTTP Settings: Max Connections 5000 | Max Idle 60 seconds

Endpoint Format: https://{resource-name}.openai.azure.com/openai/v1/{path}

Note: Bifrost uses the Azure OpenAI v1 API. No api-version query parameter is needed.

## Setup & Configuration

See the Setup & Configuration section at the top of this page for authentication instructions and full configuration examples.
