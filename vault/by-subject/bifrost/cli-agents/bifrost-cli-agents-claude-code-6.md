---
title: "Claude Code: FAQs"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Claude Code: FAQs."
relates_to: ["bifrost-cli-agents-claude-code", "bifrost-cli-agents-claude-code-5", "bifrost-cli-agents-claude-code-7"]
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Claude Code: FAQs.

## FAQs

<AccordionGroup>
  <Accordion title="`SDK auth failed: HTTP 405 ...` after clicking Re-authenticate">
    The full error reads:

    ```
    SDK auth failed: HTTP 405: Invalid OAuth error response: SyntaxError: JSON Parse error:
    Unexpected identifier "Method". Raw body: Method Not Allowed
    ```

    This appears whenever the [gateway auth mode](../mcp/gateway-auth) is `headers`: clicking **Re-authenticate** makes Claude Code probe `/register` (RFC 7591 Dynamic Client Registration), but registration and discovery aren't served in that mode, so the SDK logs the parse error. The `/mcp` connection itself keeps working.

    To make Re-authenticate work, switch `mcp_server_auth_mode` to `both` or `oauth` — Bifrost then serves real Dynamic Client Registration and the error disappears. If you're staying on `headers`, use **Reconnect** in the `/mcp` panel to refresh tools instead. See the upstream [Claude Code bug report](https://github.com/anthropics/claude-code/issues/46640) for context.
  </Accordion>

  <Accordion title="`Got new credentials, but bifrost rejected them on reconnect`">
    Claude Code completed an OAuth flow, but the token it presented to `/mcp` was rejected. Two common causes:

    1. **You recently switched `mcp_server_auth_mode`.** Claude Code caches OAuth state per server, and tokens issued under the old mode are no longer accepted. Remove and re-add the server (`claude mcp remove bifrost`, then add it again).
    2. **A VK header is being sent alongside the OAuth token.** Bifrost rejects requests carrying two credential types at once (`conflicting credentials`). This typically happens in `both` mode when the VK is configured under a non-standard header: Claude Code only treats a configured `Authorization` header as "use header auth" — with `x-bf-vk` or `X-Api-Key` it may still run the OAuth flow and then send the OAuth token *and* your VK header together, which Bifrost rejects.

## FAQs (cont. 1)

    In `both` mode, configure the VK as `Authorization: Bearer <vk>` (not `x-bf-vk` / `X-Api-Key`), or drop the header entirely and authenticate via OAuth.
  </Accordion>

  <Accordion title="`Failed to reconnect to bifrost.` and the MCP shows status `failed`">
    You'll see this when clicking **Reconnect** in `/mcp` if the request reaches Bifrost without a valid identity:

    * No `Authorization` / `x-bf-vk` / `X-Api-Key` header and `enforce_auth_on_inference=true`
    * Sending only `x-bf-mcp-session-id` while `enforce_auth_on_inference=true`
    * A VK that doesn't exist or has been disabled

    Fix: either send a valid active VK in your header config, or set `enforce_auth_on_inference=false` if you intend to use session-id (or unauthenticated) callers. After updating the header, re-add the server or click **Reconnect** again.
  </Accordion>

  <Accordion title="MCP is connected but no tools are showing up">
    Three things to check, in order:

    1. **The upstream MCP is still connected in Bifrost.** Bifrost's health monitor marks a server `disconnected` after 5 consecutive failed pings, and disconnected servers serve zero tools. Reconnect from the Bifrost MCP page or via `POST /api/mcp/client/{id}/reconnect`.
    2. **The attached VK allows the tools.** If you're sending a VK, its `mcp_configs` allowlist must include the MCP client name and the tools you expect to see. A VK with no entry for that MCP exposes none of its tools.
    3. **The MCP isn't running in [Code Mode](/mcp/code-mode).** Code-mode MCPs don't expose their raw tools through `tools/list` — they're exposed as **meta tools** (`list_tools`, `call_tool`, etc.) that the LLM uses to discover and call the underlying tools indirectly. From a stock MCP client's perspective the server looks like it only has a handful of meta tools.
  </Accordion>
