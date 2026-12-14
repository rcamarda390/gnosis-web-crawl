---
title: "Audit Logs: Configuration Fields (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: Configuration Fields (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-3.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: Configuration Fields (cont. 1).

## Configuration Fields (cont. 1)

| Field | Type | Description |
| - | - | - |
| archive_interval | string | Archival window size, as a Go duration string (e.g. "6h"). Also the nominal period of the archival job. Default: "24h". Minimum: "5m" (lower values are clamped up). |
| archive_grace_period | string | How long a window is held open past its end before it may be archived, absorbing clock skew and late inserts. Must be strictly less than archive_interval. Default: "15m". |
| archive_max_object_bytes | integer | Uncompressed JSONL size at which a new part object is started. Default: 134217728 (128 MiB). Minimum 1 MiB, maximum 4 GiB. |

> [!NOTE]
>
> The archive_* fields only take effect when object_storage is configured.
>
> config.schema.json constrains these fields, so an editor wired to it (via $schema) will flag a malformed duration like "6 hours" or an out-of-range archive_max_object_bytes as you type. The gateway itself does not reject such values at startup: each field is normalized independently at runtime, so a value that gets past the schema falls back to its default or is clamped into range rather than failing startup. A typo like "6 hours" silently yields the 24h default, and archive_interval: "10s" is quietly raised to the 5m floor.
>
> Because a bad value fails quietly rather than loudly, confirm what actually took effect from the startup log line, which reports all three:
>
> ```
> audit log archive routine started (interval: 24h0m0s, grace: 15m0s, max part size: 134217728 bytes)
> ```

## What gets recorded

Every create, update and delete on the management API writes an audit event, including changes to /api/config.

Reads are not recorded by default, since dashboard polling would bury the changes. These reads are still recorded:

* Revealing or copying a virtual key (/reveal, /copy), named virtual_key.secret_revealed and virtual_key.secret_copied.
* Exporting audit logs and downloading skill bundles.
* SSO login callbacks, and any request a handler tags with an explicit action or a high severity.

Set include_reads to true to record every GET as before.

Messages to the Bifrost MCP on POST /v1/mcp are reads too. A tool call runs as a request to the route the tool maps to, and that request is recorded under its own event name with the caller as initiator, so calling createVirtualKey through the Bifrost MCP writes a virtual_key.created row. With include_reads on, each message also gets a row of its own: bifrost_mcp.initialized, bifrost_mcp.tools_listed, bifrost_mcp.tool_called (action access, the tool's name as target ID) or bifrost_mcp.message_received for any other method.

Each event also carries what changed, who acted and how:

| Field | Description |
| - | - |
| eventName | Named event in the form <resource>.<verb>, such as virtual_key.updated. Filterable. |
| changes | Before/after diff of the changed fields. Returned by get-by-id and exports, left out of list responses. |
| severity | info for routine changes, high for admin actions with a large blast radius. Filterable. |
| requestID | The request's X-Request-ID. Bifrost generates one when the caller sends none and returns it on the response. |
| authMethod | sso_login, sso_session, idp_token, auth_proxy, agent_token or api_key. |
| sessionID | A one-way hash of the dashboard session. It links events from one session without exposing the session itself. |
| onBehalfOfId | For API keys, the user who created the key. For system jobs, the user who queued the job. |
