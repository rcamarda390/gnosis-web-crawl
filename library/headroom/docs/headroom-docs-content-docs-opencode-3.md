---
title: "OpenCode Integration: Native OpenCode Plugin"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use OpenCode Integration: Native OpenCode Plugin."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode.md
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode-2.md
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode-4.md
---

# OpenCode Integration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use OpenCode Integration: Native OpenCode Plugin.

## Native OpenCode Plugin

The headroom-opencode package's default export is a native OpenCode plugin that works with both OpenCode 1.x and 2.x. It installs Headroom transport interception inside OpenCode, exposes the headroom_retrieve tool, and adds Headroom metadata (HEADROOM_ACTIVE, HEADROOM_PROXY_URL, HEADROOM_PROJECT) to the environment of shell commands OpenCode runs.

Register it in opencode.json:

```json
{
  "plugin": [
    ["headroom-opencode", { "proxyUrl": "http://127.0.0.1:8787" }]
  ]
}
```

OpenCode 2.x migrates the 1.x plugin key automatically. To configure it the 2.x way, use "plugins": [{ "package": "headroom-opencode", "options": { "proxyUrl": "http://127.0.0.1:8787" } }]. Without proxyUrl, the plugin reads HEADROOM_PROXY_URL and falls back to http://127.0.0.1:8787.

The default export has server for OpenCode 1.x and setup for OpenCode 2.x. Each version ignores the other's field. HeadroomPlugin (1.x) and headroomSetup (2.x) are also exported by name for custom wrappers.

Use this plugin when OpenCode should intercept provider traffic in-process. Use headroom wrap opencode when you want the CLI to manage the proxy, config injection, MCP registration, backups, and unwrap behavior.

The plugin routes every external HTTP(S) request through the proxy. To keep a provider or gateway off the proxy while leaving the plugin loaded, pass excludeHosts in the plugin options or set HEADROOM_OPENCODE_EXCLUDE_HOSTS before launching OpenCode. An entry matches the host and all of its subdomains; excluded requests are sent as-is, with no compression or telemetry.

```jsonc
// opencode.json
{
  "plugin": [["/path/to/headroom/providers/opencode/_dist/entry.opencode.js", { "excludeHosts": ["opencode.ai"] }]]
}
```

## Programmatic Config Helpers

The package also exports helpers for custom integrations:

```ts
import {
  buildOpencodeConfigContent,
  createHeadroomProvider,
  createHeadroomRetrieveTool,
} from "headroom-opencode";

const provider = createHeadroomProvider({ proxyPort: 8787 });
const config = buildOpencodeConfigContent({
  proxyPort: 8787,
  defaultModel: "claude-sonnet-4-6",
});
const retrieve = createHeadroomRetrieveTool({
  proxyBaseUrl: "http://127.0.0.1:8787",
});
```

## How It Works Under The Hood

1. Config injection. The wrapper writes a provider.headroom block into opencode.json. The provider uses @ai-sdk/openai-compatible, which OpenCode supports natively. Model mappings route requests through http://127.0.0.1:<port>/v1.
2. Runtime config. OPENCODE_CONFIG_CONTENT is set as an env var containing provider, plugin, and optional local MCP JSON. OpenCode reads it at startup and merges it with on-disk config.
3. MCP tools. Headroom registers headroom_compress, headroom_retrieve, and headroom_stats through headroom mcp serve unless --no-mcp is set.
4. Native plugin path. wrap loads the transport plugin from a local directory (plugins/opencode/dist/ in a checkout, headroom/providers/opencode/_dist/ in the wheel), because OpenCode 2.x only accepts local plugins as directories. The plugin uses HEADROOM_PROXY_URL or http://127.0.0.1:8787 to reach the proxy.
5. Unwrap. headroom unwrap opencode restores opencode.json from the pre-wrap backup when present, removes the provider entries Headroom recorded in opencode.json.headroom-managed.json when no backup exists, strips Headroom marker blocks for older configs, and unregisters Headroom MCP servers.
