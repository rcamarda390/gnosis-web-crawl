---
title: "CLI Reference: Environment overrides"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use CLI Reference: Environment overrides."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli-6.md
---

# CLI Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use CLI Reference: Environment overrides.

## Environment overrides

Server-level settings also exist as GNOSIS_MCP_* environment variables (see
[config.md](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md)); per-invocation switches such as --dry-run, --json,
--force, --prune, --wipe, --sitemap, --merges and --include-crawled
do not, because they answer a question about one run rather than configuring the
server. Where both exist, a flag wins over its environment variable.

## See also

- [Configuration](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md)
- [MCP tools](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-tools.md)
- [REST API](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-rest-api.md)
