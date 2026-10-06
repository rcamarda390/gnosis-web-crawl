---
title: "Code Mode: Why This Matters at Scale"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Code Mode: Why This Matters at Scale."
relates_to: ["bifrost-mcp-code-mode", "bifrost-mcp-code-mode-2", "bifrost-mcp-code-mode-4"]
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Code Mode: Why This Matters at Scale.

## Why This Matters at Scale

Take a multi-step workflow such as looking up a customer, checking their order history, applying a discount, and sending a confirmation.

### Classic MCP: every turn carries the full tool list

With classic MCP, every intermediate result returns to the model, and every next turn includes the complete set of available tool definitions again. As the number of connected MCP servers grows, the model keeps paying to reread the same tool catalog.

<Frame>
  <img src="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/mcp-classic-flow.png?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=ff63a080772498aa53d4300e368c83be" alt="Classic MCP flow where every model turn carries the full tool list and intermediate tool results" width="1528" height="1168" data-path="media/mcp-classic-flow.png" />
</Frame>

### Code Mode: discover, write once, execute once

With Code Mode, the model discovers the relevant stubs, writes a short orchestration script, and Bifrost runs the tool calls inside the Starlark sandbox. The intermediate tool results stay inside the sandbox, and the model receives the compact final output.

<Frame>
  <img src="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/mcp-codemode-flow.png?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=6e5b89a501b796858dcc4b20426f3927" alt="Code Mode flow where the model reads tool stubs, writes code, and Bifrost executes the multi-tool workflow in a sandbox" width="1496" height="1262" data-path="media/mcp-codemode-flow.png" />
</Frame>

This is why the savings grow with scale: classic MCP cost grows with every connected tool, while Code Mode cost is bounded by the files and documentation the model actually reads. In the benchmark rounds, this produced 3-4x fewer LLM round trips and input-token savings from **58.2%** to **92.8%** as tool count increased.

***

## Enabling Code Mode

Code Mode must be enabled **per MCP client**. Once enabled, that client's tools are accessed through the four meta-tools rather than exposed directly.

**Best practice:** Enable Code Mode for 3+ servers or any "heavy" server (web search, documents, databases).

<Tabs>
  <Tab title="Web UI">
    ### Enable Code Mode for a Client

    1. Navigate to **MCP Gateway** in the sidebar
    2. Click on a client row to open the configuration sheet

    <Frame>
      <img src="https://mintcdn.com/bifrost/_ilYf7u7HJP58LQG/media/ui-mcp-edit-server.png?fit=max&auto=format&n=_ilYf7u7HJP58LQG&q=85&s=d9a3599e8075b9975d7f1f7078939db8" alt="MCP Client Configuration" width="3492" height="2358" data-path="media/ui-mcp-edit-server.png" />
    </Frame>

    3. In the **Basic Information** section, toggle **Code Mode Server** to enabled
    4. Click **Save Changes**

    Once enabled:

    * This client's tools are no longer in the default tool list
    * They become accessible through `listToolFiles()` and `readToolFile()`
    * The AI can write code using `executeToolCode()` to call them
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    # When adding a new client
    curl -X POST http://localhost:8080/api/mcp/client \
      -H "Content-Type: application/json" \
      -d '{
        "name": "youtube",
        "connection_type": "http",
        "connection_string": "http://localhost:3001/mcp",
        "tools_to_execute": ["*"],
        "is_code_mode_client": true
      }'

    # Or update an existing client
    curl -X PUT http://localhost:8080/api/mcp/client/{id} \
      -H "Content-Type: application/json" \
      -d '{
        "name": "youtube",
        "connection_type": "http",
        "connection_string": "http://localhost:3001/mcp",
        "tools_to_execute": ["*"],
        "is_code_mode_client": true
      }'
    ```
  </Tab>
