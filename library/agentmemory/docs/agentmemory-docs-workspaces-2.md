---
title: "Private and team workspaces: Connect an MCP client"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Private and team workspaces: Connect an MCP client."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces.md
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces-3.md
---

# Private and team workspaces

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Private and team workspaces: Connect an MCP client.

## Connect an MCP client

For Streamable HTTP, connect directly to /agentmemory/workspace/mcp with the client’s bearer token. For stdio, supply the server origin without a path, query, fragment or embedded credentials. Pass the token through the MCP process environment. From a built checkout, launch the shim with the following command.

```sh
AGENTMEMORY_URL="$AM_URL" AGENTMEMORY_WORKSPACE_TOKEN="$AM_WORKSPACE_TOKEN" node dist/standalone.mjs
```

Use HTTPS outside loopback. Keep credentials out of arguments, prompts and checked-in configuration. Setting the workspace token, even to an empty value, disables the personal tools and local fallback in this stdio process. Leave the variable unset for a separate personal client.

Both transports list the same 14 workspace tools. Prefix each operation below with workspace_ and omit op from its arguments. For example, call workspace_search with {"team":"atlas","project":"release","query":"billing"}. Listing a tool does not grant access. The server checks the current policy for every call.

Legacy Streamable HTTP batches accept only read-only tools. Send writes and job transitions such as workspace_claim as individual requests. The server rejects a batch containing a state change with HTTP 400 before running any call, so a large export cannot hide a lease receipt.

After building, run node --import tsx eval/runner/workspace-mcp.ts to verify both transports with disposable credentials.

The stdio shim can list tools before authenticating. Verify access with an authorized workspace_search. A personal memory_* list means the host selected a different connection. The personal plugin bridge uses the daemon’s personal MCP interface.

## Save and recall

Set AM_URL to the server origin and use the developer's token. Use the same event ID for retries. A new ID represents a new event even when the message is identical.

The server filters private text before storing a batch or comparing a retry. A change confined to redacted values still counts as a retry. JSON strings under credential keys such as auth and token are redacted even when short. For nonsecret metadata, use more specific keys such as authMode and tokenKind so readers can search for those values.

```sh
curl -fsS "$AM_URL/agentmemory/workspace" \
  -H "Authorization: Bearer $AM_WORKSPACE_TOKEN" -H 'Content-Type: application/json' \
  -d '{"op":"save","team":"atlas","project":"release","eventId":"decision-37","session":"review","messages":[{"role":"user","content":"Use Zephyr for billing."},{"role":"assistant","content":"Zephyr expires on Friday."}]}'
```

Switch AM_WORKSPACE_TOKEN to the cloud reader’s token in its own environment. Keep the same team and project.

```sh
curl -fsS "$AM_URL/agentmemory/workspace" \
  -H "Authorization: Bearer $AM_WORKSPACE_TOKEN" -H 'Content-Type: application/json' \
  -d '{"op":"search","team":"atlas","project":"release","query":"billing","limit":5}'
```
