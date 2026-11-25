---
title: "Proxy Server: Context management"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Context management."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-2.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-4.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Context management.

## Context management

| Option | Default | Description |
|--------|---------|-------------|
| --mode token | | Prioritize token compression; prior turns may be rewritten for maximum savings. |
| --mode cache | default | Freeze prior turns to maximize provider prefix-cache hit rate. This is the effective default (see Savings profiles). |
| --intercept-tool-results | false | Opt into canary tool-result interceptors such as ast-grep Read outlining. Requires HEADROOM_ROLLOUT_CHANNEL=canary (or dev). |
| --no-read-lifecycle | false | Disable stale/superseded Read-output compression. |
| --code-aware / --no-code-aware | disabled | Enable or disable AST-based code compression. Requires headroom-ai[code]. |
| --code-graph | false | Enable the proxy's live code-graph file watcher for the current project. |

#### Code-memory MCP (Serena)

headroom wrap registers no code-memory MCP by default. Pass --code-memory serena (or set HEADROOM_CODE_MEMORY=serena) to register [Serena](https://github.com/oraios/serena) for semantic, symbol-level code navigation. Serena runs on demand via uvx — Headroom downloads and executes no binary of its own — and indexes the current project locally. It is opt-in because its ~20 tool definitions add about 6K tokens to every request where the agent does not defer tools, and indexing runs at each launch.

> Upgrading? Earlier releases registered Serena by default. On your next headroom wrap, Headroom removes the Serena entry it installed and says so; pass --code-memory serena to keep it. For Claude Code the entry is per project, so it is removed the next time you run headroom wrap claude (or headroom unwrap claude) in that directory. A Serena you registered yourself is left alone.

## Context management (cont. 1)

For Claude Code, the entry is written at local scope, which means it applies to the directory you wrapped and nothing else. That keeps a Serena that cannot start from breaking Claude Code sessions in unrelated projects. Pass --code-memory-scope user (or set HEADROOM_CODE_MEMORY_SCOPE=user) to register it machine-wide instead, which is how releases before #2787 behaved. If an earlier version already registered Serena machine-wide, the next headroom wrap claude --code-memory serena moves it into the project scope for you — but only when Headroom installed that entry itself; a Serena you registered by hand is left alone.

> Upgrading from tokensave? Earlier releases registered a tokensave MCP server (a downloaded Rust binary). tokensave has been retired in favour of Serena. On your next headroom wrap / headroom unwrap, Headroom removes the tokensave MCP entry it installed — nothing to migrate, since it was just an index rebuilt from your source. The leftover tokensave binary in ~/.local/bin and any .tokensave/ folders are unused and safe to delete.

By default, the proxy uses the shared ContentRouter pipeline. It routes text, logs, JSON, code, images, and tool outputs through the currently enabled compressors and preserves reversible CCR markers where applicable.

```bash
# Maximize compression
headroom proxy --mode token

# Preserve provider prefix cache stability
headroom proxy --mode cache
```
