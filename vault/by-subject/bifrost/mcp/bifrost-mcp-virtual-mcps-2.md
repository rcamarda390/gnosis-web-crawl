---
title: "Virtual MCPs: Two ways to consume a Virtual MCP"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/virtual-mcps.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Virtual MCPs: Two ways to consume a Virtual MCP."
relates_to: ["bifrost-mcp-virtual-mcps", "bifrost-mcp-virtual-mcps-3"]
---

# Virtual MCPs

> Source: https://docs.getbifrost.ai/mcp/virtual-mcps.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Virtual MCPs: Two ways to consume a Virtual MCP.

## Two ways to consume a Virtual MCP

This is the most important mental model, because the two paths behave differently.

### Through the MCP Gateway (`/mcp/<slug>`)

Point an MCP client at `http(s)://<host>/mcp/<slug>`. The slug **narrows** the connection to exactly that one vMCP: `tools/list` returns only that vMCP's tools, even if the same virtual key has other vMCPs or direct MCP grants. The connecting client executes each `tools/call` itself.

The plain `/mcp` endpoint (no slug) is different: it exposes the **whole-key union** (all the key's vMCPs plus its direct MCP client grants), not a single vMCP.

### Through the LLM Gateway (`/v1/chat/completions`)

On a chat request, there is **no slug selection**. Every vMCP attached to the virtual key on the request has its tools folded into that key's tool union, and that union is what the model sees. A vMCP and a raw MCP grant are indistinguishable once folded. Auto-executable tools run server-side in the agent loop; others are returned to the caller to execute.

<Note>
  Same key, same vMCPs: the MCP gateway isolates per slug, while the LLM gateway always gives the whole union. Use [MCP tool filtering](/features/governance/mcp-tools) headers (`x-bf-mcp-include-clients` / `x-bf-mcp-include-tools`) to narrow the LLM path further; they can only narrow the key's grant, never widen it.
</Note>

***

## Configuration

<Tabs group="config-method">
  <Tab title="Web UI">
    ### Create

    1. Navigate to **Workspace** -> **Virtual MCPs**, then click **Create**. A four-step wizard opens: **General -> Tools -> Access -> Review**.

    <Frame>
      <img src="https://mintcdn.com/bifrost/C4cl6jGxZkESS-hO/media/mcp/ui-virtual-mcp-list.png?fit=max&auto=format&n=C4cl6jGxZkESS-hO&q=85&s=67c4c3ca88573482ebe9bccf437e3c3f" alt="Virtual MCPs list page with create button" width="1738" height="1198" data-path="media/mcp/ui-virtual-mcp-list.png" />
    </Frame>

    2. **General** - Enter a **Name** (required). Optionally set an **Endpoint slug** (leave blank to derive it from the name) and a **Description**, and toggle **Enabled**. The page you'll be served at is previewed as `/mcp/<slug>`.

    <Frame>
      <img src="https://mintcdn.com/bifrost/C4cl6jGxZkESS-hO/media/mcp/ui-virtual-mcp-wizard-general.png?fit=max&auto=format&n=C4cl6jGxZkESS-hO&q=85&s=c3ce6752ad5572f3549be937fccbed02" alt="Virtual MCP wizard General step with name, slug, description" width="1738" height="1198" data-path="media/mcp/ui-virtual-mcp-wizard-general.png" />
    </Frame>

    3. **Tools** - Add one or more MCP servers. For each, choose **Allow All Tools** (`*`) or pick a specific subset.

    <Frame>
      <img src="https://mintcdn.com/bifrost/C4cl6jGxZkESS-hO/media/mcp/ui-virtual-mcp-wizard-tools.png?fit=max&auto=format&n=C4cl6jGxZkESS-hO&q=85&s=b3bbe59a496cfad9430f7daf8db9d839" alt="Virtual MCP wizard Tools step selecting servers and tools" width="1738" height="1198" data-path="media/mcp/ui-virtual-mcp-wizard-tools.png" />
    </Frame>

    4. **Access** - Optionally stage one or more virtual keys to attach on creation.
