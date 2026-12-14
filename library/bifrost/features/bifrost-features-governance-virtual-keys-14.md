---
title: "Virtual Keys: Error Responses (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys: Error Responses (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-13.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys: Error Responses (cont. 1).

## Error Responses (cont. 1)

* MCP Tool Not Allowed (403)

```json theme={null}
{
  "type": "mcp_tool_blocked",
  "status_code": 403,
  "error": {
    "message": "MCP tool 'filesystem-write_file' is not allowed for virtual key 'my-key'"
  }
}
```

* Relay Not Allowed (403), see Relay access

```json theme={null}
{
  "type": "relay_blocked",
  "status_code": 403,
  "error": {
    "message": "Relay 'web-search' is not allowed for virtual key 'my-key'"
  }
}
```
