---
title: "Claude Code: Models, managed settings and telemetry"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Code: Models, managed settings and telemetry."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-5.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-7.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Code: Models, managed settings and telemetry.

## Models, managed settings and telemetry

* Inference goes to /gateway/claude-code/v1/messages and behaves like the /anthropic route, including model resolution and provider-prefixed model IDs. Set CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1 on the client (for example via managed settings below) to fill the /model picker from /gateway/claude-code/v1/models.

* Managed settings: anything you put in gateways.claude_code.managed_settings (or the Managed settings editor in the UI) is served to every signed-in Claude Code client as its managed-settings.json, and refreshed about hourly:

  ```json theme={null}
  "gateways": {
    "claude_code": {
      "enabled": true,
      "managed_settings": {
        "env": { "CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY": "1" },
        "permissions": { "deny": ["WebFetch"] }
      }
    }
  }
  ```

* Telemetry: while signed in to a gateway, Claude Code sends its OpenTelemetry exports (metrics, logs and traces) to the gateway. By default Bifrost acknowledges and discards them. Turn on telemetry to forward them to your own OTLP/HTTP collectors instead:

  ```json theme={null}
  "gateways": {
    "claude_code": {
      "enabled": true,
      "telemetry": {
        "enabled": true,
        "destinations": [
          { "endpoint": "https://otel-collector.example.com", "headers": { "authorization": "env.OTEL_COLLECTOR_TOKEN" } }
        ],
        "drop_attributes": ["prompt"]
      }
    }
  }
  ```

  Each export is sent as OTLP/HTTP protobuf to <endpoint>/v1/metrics, /v1/logs or /v1/traces. Before forwarding, Bifrost:

## Models, managed settings and telemetry (cont. 1)

  * stamps the identity the developer signed in as on every resource: bifrost.gateway.client, bifrost.auth.mode, and bifrost.virtual_key.id, bifrost.virtual_key.name, bifrost.team.id and bifrost.customer.id for a virtual key, or enduser.id for an account. Any of these attributes the client sent itself are removed first, so one developer's telemetry cannot be made to look like another's;
  * removes every attribute named in drop_attributes, at every level. Claude Code includes prompt text and tool details only when developers enable that in their own settings; list those keys here if they must not leave Bifrost.

  Header values can be plain values or env./vault. references, like provider keys. A plain value is stored in the configuration database and is redacted in the dashboard and the config API; config.json keeps it readable as written. Use an env./vault. reference to keep the credential out of both. Forwarding is asynchronous: the client is answered as soon as an export is queued, and a slow or unavailable collector never slows a session. The queue holds at most 10,000 exports or 64 MB; past that, new exports are dropped and counted. Queue depth, drops and forwarding errors are exported on /metrics as bifrost_client_gateway_telemetry_*.

| Endpoint (under /gateway/claude-code) | Purpose |
| - | - |
| GET /.well-known/oauth-authorization-server | Sign-in discovery |
| POST /oauth/device_authorization, POST /oauth/token, POST /oauth/revoke | Device sign-in, token refresh, sign-out |
| POST /v1/messages, POST /v1/messages/count_tokens, GET /v1/models | Inference |
| GET /managed/settings | Managed settings |
| POST /v1/metrics, /v1/logs, /v1/traces | Telemetry (discarded, or forwarded when telemetry is on) |

> [!NOTE]
>
> Gateway sign-in always runs the browser flow, so it does not suit unattended CI jobs. Use a virtual key with ANTHROPIC_AUTH_TOKEN there.
