---
title: "Per-User Headers: Setup (cont. 3)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Per-User Headers: Setup (cont. 3)."
relates_to: ["bifrost-mcp-auth-per-user-headers", "bifrost-mcp-auth-per-user-headers-3", "bifrost-mcp-auth-per-user-headers-5"]
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Per-User Headers: Setup (cont. 3).

## Setup (cont. 3)

    **Lifecycle across restarts and config edits:** the verified state (discovered tools) is server-side and survives restarts and config.json re-syncs, including edits to `per_user_header_keys` — new keys apply to end-user submissions without re-verification. The key list cannot be *emptied*, though: an edit that removes all keys is ignored and the stored keys kept (with a warning at boot). Immutable fields — `auth_type`, `connection_type`, `connection_string`, `stdio_config` — cannot be changed after creation: file edits to them are ignored with a boot warning, matching the update API. Delete the client and re-declare it to change them.
  </Tab>
</Tabs>

***

## Static admin headers

`per_user_headers` clients can carry both:

* **Per-user values** — what each end-user submits (e.g., `X-API-Key`, `X-Tenant-ID`)
* **Static admin headers** — what the admin sets once and is sent on every per-user request (e.g., `X-Region`, `X-Tenant-Class`)

There is a strict separation between the two:

1. Static admin headers are **not** allowed to override per-user header names. If `X-API-Key` appears in both `per_user_header_keys` and `headers`, the static value is dropped on the wire — the per-user value wins.
2. `Authorization` is treated as a credential by Bifrost and is **never** exposed to connect-plugins or accidentally leaked.
3. Static admin headers are visible to connect-plugins (so a plugin can read e.g. `X-Region` and mutate it); per-user values aren't.

***

## Editing the schema

If the admin later changes `per_user_header_keys` (adds, removes, or renames a required header), all existing credentials for that MCP server flip to `needs_update`. End-users will see an `mcp_auth_required` payload on the next tool call and be sent back to the submission form to fill in the new schema. Their old values are preserved where the key still matches — the form pre-shows which keys are already on file (names only, never values). The retained [admin discovery credential](#admin-discovery-credential) flips to `needs_update` too, which surfaces as a `needs_reauth` badge on the client until the admin re-runs verification with values for the new schema.

<Tabs>
  <Tab title="Web UI">
    1. Open the MCP client in the **MCP Gateway** registry
    2. Click **Edit**
    3. Update **Required Headers**
    4. Click **Save**

    <Frame>
      <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-per-user-headers-update.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=c5ff8a7d87e317a141a043855621eb28" alt="End-user submission form mid-fill, with required header inputs and an admin-context block showing the names of static headers that will accompany the request" width="3492" height="2366" data-path="media/ui-mcp-per-user-headers-update.png" />
    </Frame>

    Existing per-user rows flip to `needs_update`. The next tool call from each user triggers a fresh submission.
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/mcp/client/mcp_client_abc123 \
      -H "Content-Type: application/json" \
      -d '{
        "per_user_header_keys": ["X-API-Key", "X-Tenant-ID", "X-Workspace"]
      }'
    ```
  </Tab>
</Tabs>

***
