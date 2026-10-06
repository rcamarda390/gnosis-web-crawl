---
title: "AI Platform Compatibility"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/compatibility.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use AI Platform Compatibility."
relates_to: ["atlassian-mcp-docs-compatibility-2"]
---

# AI Platform Compatibility

> Source: https://mcp-atlassian.soomiles.com/docs/compatibility.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AI Platform Compatibility.

> Platform compatibility matrix — Claude Desktop, Cursor, Cline, and Cloud vs Server/DC feature comparison

MCP Atlassian works with any MCP-compatible client. This page documents platform-specific notes and known issues.

## Compatibility Matrix

| Platform | Status | Transport | Notes |
| - | - | - | - |
| Claude Desktop | Fully supported | stdio | Primary development target |
| Cursor | Fully supported | stdio | |
| Windsurf | Fully supported | stdio | |
| VS Code (Copilot) | Supported | stdio | See [Copilot setup](#github-copilot) |
| Vertex AI / Google ADK | Supported | stdio / HTTP | Schema sanitization applied automatically |
| Amazon Bedrock | Compatible | stdio / HTTP | Not explicitly tested |
| LiteLLM | Compatible | stdio / HTTP | Passes schemas to underlying provider |
| OpenAI Gateway | Compatible | stdio / HTTP | |
| ChatGPT | Not tested | HTTP | See [ChatGPT notes](#chatgpt) |

## MCP stdio readiness probe

Maintainers can exercise the public MCP initialize and `tools/list` boundary
without depending on FastMCP internals:

```bash theme={null}
uv run python scripts/mcp_wire_probe.py \
  --server-command uv \
  --server-arg=run \
  --server-arg=mcp-atlassian
```

The default probe does not invoke any Atlassian tool. It emits machine-readable
JSON with the negotiated protocol version, discovered tool names, and installed
versions of MCP, MCP types, FastMCP, FastMCP slim, and cryptography. Missing
distributions are reported as `null`, making the output useful for comparing
supported SDK and framework environments.

Version-specific test lanes can make protocol negotiation an explicit gate:

```bash theme={null}
uv run python scripts/mcp_wire_probe.py \
  --server-command uv \
  --server-arg=run \
  --server-arg=mcp-atlassian \
  --expect-protocol-version=2025-11-25 \
  --expect-tool-absent=jira_create_issue
```

The expected revision is lane-specific. Do not infer it from the installed MCP
SDK major version: an SDK can retain an older protocol revision unless the
newer protocol era is explicitly selected. See the MCP 2 / FastMCP 4 findings
in [issue #1541](https://github.com/sooperset/mcp-atlassian/issues/1541).

Repeat `--expect-tool-present` or `--expect-tool-absent` to make public tool
discovery an explicit gate. These checks run immediately after `tools/list` and
before any optional staging reads, so they can diagnose policy visibility
without contacting Atlassian. Contradictory expectations fail as a probe
configuration error.

An explicit `--staging-dc-pat` profile can additionally call one fixed Jira DC
issue and one fixed Confluence DC page. Configure these variables securely
before running it:
