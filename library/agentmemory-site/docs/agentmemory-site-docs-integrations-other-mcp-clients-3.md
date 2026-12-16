---
title: "Other MCP clients: Connect by URL"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/other-mcp-clients.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Other MCP clients: Connect by URL."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients-2.md
---

# Other MCP clients

> Source: https://www.agent-memory.dev/docs/integrations/other-mcp-clients.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Other MCP clients: Connect by URL.

## Connect by URL

Some MCP clients connect to a server by URL and start no local process. For these, agentmemory serves MCP over Streamable HTTP on the same port as the REST API:
```text theme={"dark"}
http://localhost:3111/agentmemory/mcp
```
Give the client that URL and an Authorization: Bearer  header. The secret is the value of AGENTMEMORY\_SECRET, or the content of ~/.agentmemory/secret when you did not set one.
To check the endpoint by hand:
```bash theme={"dark"}
curl -s http://localhost:3111/agentmemory/mcp \
-H "Authorization: Bearer $(cat ~/.agentmemory/secret)" \
-H "Content-Type: application/json" \
-d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"curl","version":"1"}}}'
```
The answer is one JSON object with the server name and its capabilities.
\* The endpoint serves the daemon's enabled tools plus MCP resources and prompts. The published stdio shim advertises tools only. AGENTMEMORY\_TOOLS and slot gating apply to daemon-backed tool lists on both transports.
\* Each request gets one JSON response. The server opens no event stream and keeps no session, so GET and DELETE return 405.
\* It accepts MCP protocol revisions 2025-03-26 to 2025-11-25 and 2026-07-28.
\* A client on another machine needs TLS in front of the server. See [Remote and shared servers](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).

## Agents and frameworks without a connector

agentmemory has no dedicated connector for Qoder, LangChain, deepagents, or other agent frameworks, and the project has not tested them. Two generic paths do not depend on a connector:
\* \*\*MCP.\*\* If the agent or framework can start a stdio MCP server, give it the npx -y @agentmemory/mcp command above. Its tools then appear like any other MCP tools. See [MCP tools](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md).
\* \*\*REST.\*\* Call the HTTP API from your own code with the bearer token. See the [API quickstart](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-save-and-recall.md) and the [REST API](by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api.md).
Both paths give you save and recall on request. They do not capture sessions automatically; see [MCP only or hooks](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-capture-modes.md).
Sandboxed clients (Flatpak, Snap, restrictive containers) that cannot reach the host's localhost should also set "AGENTMEMORY\_FORCE\_PROXY": "1" and point AGENTMEMORY\_URL at a route the sandbox can reach.
Adapter sources: src/cli/connect/dsh.ts, src/cli/connect/openhuman.ts.
