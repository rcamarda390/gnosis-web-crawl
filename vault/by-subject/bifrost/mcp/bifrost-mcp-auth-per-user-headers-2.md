---
title: "Per-User Headers: How it works (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Per-User Headers: How it works (cont. 1)."
relates_to: ["bifrost-mcp-auth-per-user-headers", "bifrost-mcp-auth-per-user-headers-3"]
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Per-User Headers: How it works (cont. 1).

## How it works (cont. 1)

<Frame>
  <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-headers-submit.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=a45522783a11af1ed45fd7e87675b1a7" alt="Per-user headers submission landing page at /workspace/mcp-sessions/auth?flow=<id>&kind=headers, showing required header inputs" data-og-width="3492" width="3492" data-og-height="2366" height="2366" data-path="media/ui-mcp-per-user-headers-submit.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-headers-submit.png?w=280&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=0bca3036842372f03ccac08273e8e1ee 280w, https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-headers-submit.png?w=560&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=62c4471f5029ae61f96496645853a11c 560w, https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-headers-submit.png?w=840&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=7004a67e81439e2e7389d89697339840 840w, https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-headers-submit.png?w=1100&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=6d64e83d2f6fe2a5740ef765cb0a6ccd 1100w, https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-headers-submit.png?w=1650&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=91c874b0a2ae84c26b647cc10ce82abf 1650w, https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-headers-submit.png?w=2500&fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=77c5b998731330f0fa32ce4875d24e9b 2500w" />
</Frame>

***

## Setup

The admin configures the MCP client once, declaring the schema (header names) end-users will need to fill in. During setup, Bifrost asks the admin for sample values, runs a one-time upstream verify, and discovers the tool list — same as the per-user OAuth setup pattern, just with a values form instead of an OAuth popup. When verification runs through the `verify-headers` flow, the sample values are retained as the [admin discovery credential](#admin-discovery-credential) used to keep the tool list fresh; values passed inline on the create call are still used once and discarded.

<Tabs>
  <Tab title="Web UI">
    1. Navigate to **MCP Gateway** in the sidebar
    2. Click **New MCP Server**
    3. Pick **HTTP** or **SSE** as the connection type, fill in the **Connection URL**
    4. Set **Auth Type** to **Per-User Headers**
    5. Fill in **Required Headers** — comma-separated list of header names each caller must supply (e.g. `X-API-Key, X-Tenant-ID`). Values are submitted per-user — never stored on this MCP config.
    6. (Optional) Fill in **Static Headers** — admin-set headers that accompany every per-user request (e.g. a fixed tenant ID). These are visible to plugins; the per-user values aren't.
    7. Click **Create** — a dialog opens asking for sample header values to run a one-time verify
    8. Enter sample values, click **Run Test**
    9. On success, the MCP client is persisted with the discovered tool list

    <Frame>
      <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-auth-per-user-headers-verify-dialog.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=766a588c0164d31e040fdbabc568189e" alt="Per-user headers verify dialog asking the admin for sample values before persisting the MCP client" width="3492" height="2366" data-path="media/ui-mcp-auth-per-user-headers-verify-dialog.png" />
    </Frame>
  </Tab>
