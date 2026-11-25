---
title: "AI Platform Compatibility: MCP stdio readiness probe (cont. 1)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/compatibility.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use AI Platform Compatibility: MCP stdio readiness probe (cont. 1)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-compatibility.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-compatibility-3.md
---

# AI Platform Compatibility

> Source: https://mcp-atlassian.soomiles.com/docs/compatibility.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI Platform Compatibility: MCP stdio readiness probe (cont. 1).

## MCP stdio readiness probe (cont. 1)

| Variable | Purpose |
| - | - |
| MCP_READINESS_JIRA_URL | Jira DC staging URL |
| MCP_READINESS_JIRA_PAT | Jira DC staging personal access token |
| MCP_READINESS_JIRA_ISSUE_KEY | Fixed issue approved for a read probe |
| MCP_READINESS_CONFLUENCE_URL | Confluence DC staging URL |
| MCP_READINESS_CONFLUENCE_PAT | Confluence DC staging personal access token |
| MCP_READINESS_CONFLUENCE_PAGE_ID | Fixed page approved for a read probe |
| MCP_READINESS_MAX_RPM | Optional request rate from 1–30; defaults to 30 |

Then add the live-profile flag to the preceding command:

```bash theme={null}
uv run python scripts/mcp_wire_probe.py \
  --server-command uv \
  --server-arg=run \
  --server-arg=mcp-atlassian \
  --staging-dc-pat
```

The profile fails closed: it forces read-only mode, exposes only
jira_get_issue and confluence_get_page, disables retries, limits concurrency
to one, and caps traffic at 30 requests per minute. It stops before a live call
if any unexpected tool is exposed. Output records only protocol and result
shape—it excludes credentials, URLs, request identifiers, and response bodies.

Direct-call policy regressions, including GHSA-3r68, are tested hermetically
with a mocked backend. The live staging profile intentionally does not call a
hidden write tool: if policy had regressed, such a canary could perform the
write it was intended to detect.

Passing this probe verifies the public MCP behaviors it exercises; it does not
by itself establish compatibility with a future FastMCP major version.

## Schema Compatibility

MCP Atlassian includes automatic schema sanitization to ensure compatibility with strict AI platforms:

* anyOf flattening: Pydantic v2 generates anyOf patterns for optional parameters (T | None). These are automatically collapsed to simple {"type": T} before schemas are sent to clients, since Vertex AI and Google ADK reject anyOf alongside default or description fields.
* No zero-argument tools: All tools have at least one parameter, which is required by some OpenAI-compatible gateways.
* All properties have explicit type: Required by Vertex AI.
* No $defs / $ref: All schemas are fully inlined.

These constraints are enforced by CI tests across all tools.

## Platform-Specific Notes

### GitHub Copilot

GitHub Copilot's coding agent supports MCP servers via stdio transport. Key configuration notes:

1. Configure the MCP

Follow the [installation docs for GitHub Copilot](by-subject/atlassian-mcp/docs/atlassian-mcp-docs-installation.md).

2. Verify tool discovery

If Copilot reports "Retrieved 0 tools", ensure you are using mcp-atlassian >= 0.16.0 (which includes FastMCP updates for better protocol compliance). Current releases run on FastMCP v3 (>=3.4.4,<4.0.0) while exposing the standard MCP protocol over stdio and HTTP, so MCP clients do not need FastMCP installed. If an older client still cannot discover tools, update the client to a current MCP-compatible release.

3. Docker alternative

When using Docker, expose via stdio (not HTTP):

```json theme={null}
{
  "mcpServers": {
    "mcp-atlassian": {
      "command": "docker",
      "args": [
        "run", "-i", "--rm",
        "-e", "JIRA_URL=https://your-instance.atlassian.net",
        "-e", "JIRA_USERNAME=your-email@example.com",
        "-e", "JIRA_API_TOKEN=your-api-token",
        "ghcr.io/sooperset/mcp-atlassian:latest"
      ]
    }
  }
}
```

### Vertex AI / Google ADK

Vertex AI enforces strict JSON Schema validation. The automatic anyOf flattening resolves the INVALID_ARGUMENT errors previously reported with Google ADK.

If you encounter schema errors, ensure you are running the latest version:

```bash theme={null}
uvx mcp-atlassian@latest
```

### ChatGPT

ChatGPT's MCP integration has reported vague "violates guidelines" errors. This may be related to schema validation but no specific diagnostics are available. If you encounter this, please [open an issue](https://github.com/sooperset/mcp-atlassian/issues) with the exact error message.
