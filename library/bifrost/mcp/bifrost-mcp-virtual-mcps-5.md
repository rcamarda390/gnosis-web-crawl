---
title: "Virtual MCPs: Enterprise scoping"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/virtual-mcps.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual MCPs: Enterprise scoping."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md
  - by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps-4.md
---

# Virtual MCPs

> Source: https://docs.getbifrost.ai/mcp/virtual-mcps.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual MCPs: Enterprise scoping.

## Enterprise scoping

Enterprise builds add scoping on top of the open-source feature:

* Access profiles grant a whole vMCP (and all its tools) to every user in the profile.
* Data Access Control governs which vMCPs each operator can see in the UI.
* Projects can be assigned vMCPs.
* Clustering propagates vMCP definition and assignment changes across nodes.

See [Virtual MCPs (Enterprise)](by-subject/bifrost/enterprise/bifrost-enterprise-virtual-mcps.md) for details.

## Troubleshooting

### A client gets 403 at /mcp/<slug>

Cause: the virtual key isn't attached to that vMCP (or the key is invalid/expired).
Fix: attach the vMCP to the key, and confirm the key is active.

### The endpoint returns nothing / the vMCP isn't served

Cause: the vMCP is disabled, or all its source clients were removed.
Fix: enable it from the table toggle; check its source MCP clients still exist.

### A tool is missing from tools/list

Cause: the tool isn't in the vMCP's per-client selection, or it's blocked by the key's own MCP allow-list.
Fix: add the tool to the vMCP's spec; check the key's [MCP tool filtering](by-subject/bifrost/features/bifrost-features-governance-mcp-tools.md).

### I can't change the slug

Expected: slugs are immutable after creation. Create a new vMCP with the desired slug and migrate clients if you need a different path.

## Next steps

* [MCP tool filtering](by-subject/bifrost/features/bifrost-features-governance-mcp-tools.md) - Per-key allow-lists that also apply to vMCP tools.
* [Tool execution](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md) - How tool calls are resolved and run.
* [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) - The credential a vMCP attaches to.
* [Virtual MCPs (Enterprise)](by-subject/bifrost/enterprise/bifrost-enterprise-virtual-mcps.md) - Access-profile, DAC, project, and cluster scoping.
