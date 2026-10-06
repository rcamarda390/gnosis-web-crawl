---
title: "Overview: Recommended: disable auto tool injection"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Recommended: disable auto tool injection."
relates_to: ["bifrost-mcp-overview", "bifrost-mcp-overview-7", "bifrost-mcp-overview-9"]
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Recommended: disable auto tool injection.

## Recommended: disable auto tool injection

When Bifrost serves both inbound LLM requests **and** acts as an upstream MCP server (this page), the same tools can end up being injected twice — once because the LLM Gateway auto-includes every configured MCP tool on every inference request, and once because the inbound MCP client itself fetched the tool list from `/mcp`. The model sees the same tool name from two sources and may behave erratically (duplicate tool calls, refusal, or confused arguments).

Turn **Disable Auto Tool Injection** on in your client config. MCP tools will then only be attached to inference requests when the caller explicitly opts in via the `x-bf-mcp-include-tools` request header (and the calling Virtual Key still has to allow them). Outbound MCP clients (Claude Desktop, Cursor, etc.) keep working because they discover tools through `/mcp` directly.

<Tabs>
  <Tab title="Web UI">
    1. Navigate to **Settings → MCP** in the sidebar
    2. Toggle **Disable Auto Tool Injection** on
    3. Click **Save**

    <Frame>
      <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-config-mcp-disable-auto-tool-inject.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=7f26b6a0f71996ed749a5f6d2d944408" alt="Settings → MCP panel with the Disable Auto Tool Injection toggle highlighted" width="3524" height="2400" data-path="media/ui-config-mcp-disable-auto-tool-inject.png" />
    </Frame>
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/config \
      -H "Content-Type: application/json" \
      -d '{
        "client_config": {
          "mcp_disable_auto_tool_inject": true
        }
      }'
    ```

    `PUT /api/config` merges the supplied `client_config` into the existing one — other fields are unchanged.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "client": {
        "mcp_disable_auto_tool_inject": true
      }
    }
    ```
  </Tab>
</Tabs>

## Recommended: disable auto tool injection (cont. 1)

After flipping it on, callers that still want auto-injected tools on the inference path can opt in per-request:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-mcp-include-tools: filesystem-*,github-create_issue" \
  -d '{ "model": "openai/gpt-4o", "messages": [...] }'
```

***

## Security Considerations

<Warning>
  The MCP Gateway exposes tools to external clients. Consider these security measures:
</Warning>

## 1. Enable Virtual Key Enforcement

Always enable `enforce_auth_on_inference` in production:

```json theme={null}
{
  "client": {
    "enforce_auth_on_inference": true
  }
}
```

This ensures all MCP requests require a valid Virtual Key.

## 2. Use HTTPS

Deploy Bifrost behind a reverse proxy (nginx, Cloudflare, etc.) with TLS enabled:

```
MCP Client → HTTPS → Reverse Proxy → HTTP → Bifrost Gateway
```

## 3. Limit Tool Access

Use Virtual Keys to limit which tools each client can access. Follow the principle of least privilege.

## 4. Network Restrictions

Consider network-level restrictions to limit which IPs can access the MCP endpoint.

***

## Troubleshooting

<AccordionGroup>
  <Accordion title="No tools showing up">
    1. Verify MCP clients are connected in Bifrost
    2. Check that `tools_to_execute` includes the expected tools
    3. If using Virtual Keys, verify the VK has MCP tool access configured
  </Accordion>

  <Accordion title="Virtual Key authentication failing">
    1. Ensure the Virtual Key exists and is active
    2. Check the header format (Bearer prefix for Authorization)
    3. Verify `enforce_auth_on_inference` setting matches your setup
  </Accordion>
</AccordionGroup>

***

***
