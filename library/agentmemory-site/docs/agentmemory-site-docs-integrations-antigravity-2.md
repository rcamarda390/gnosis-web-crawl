---
title: "Antigravity: Antigravity (continued 3)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/antigravity.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Antigravity: Antigravity (continued 3)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-antigravity.md
---

# Antigravity

> Source: https://www.agent-memory.dev/docs/integrations/antigravity.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Antigravity: Antigravity (continued 3).

## Antigravity (continued 3)

> > [!WARNING]
> >
> > agy runs hook commands with no shell: it strips no quotes and offers no escaping, so a space anywhere in the plugin path produces hooks that load but never run. The installer refuses to install hooks when the resolved path contains whitespace and says so; reinstall agentmemory under a space-free path to use --with-hooks. MCP works either way. Verified against agy 1.0.15.

> [!NOTE]
>
> Upgrading from an older agentmemory. Before this release, the IDE adapter wrote into Antigravity's own application-support directory (~/Library/Application Support/Antigravity/User/ on macOS, ~/.config/Antigravity/User/ on Linux) with shell-style env placeholders Antigravity never expanded. If you connected before this release, inspect your agentmemory MCP entry, then rerun the matching connect command with --force to move it into the shared ~/.gemini/config/mcp_config.json and drop the placeholders. Other servers and hook bundles in that file are preserved; custom values on the agentmemory entry itself must be reapplied.

## Capture behavior and limits

Hook commands need a path without spaces. On Windows the connector tries the short (8.3) path first. If it cannot find a suitable path, it prints manual hook instructions; MCP can still be configured. After moving or upgrading the package, rerun the matching connect command with --with-hooks to refresh absolute script paths.

* The first model invocation opens the session. With AGENTMEMORY_INJECT_CONTEXT=true, recalled context is passed back through Antigravity's injectSteps response.
* Tool names, inputs, and reported failures are captured. Native PostToolUse payloads currently omit successful tool output, so full output replay is not available through this hook alone.
* Explicit user prompts are backfilled from the host transcript once execution goes fully idle. Repeated backfills and tool deliveries use stable event ids, so nothing is stored twice.
* Idle Stop closes the session once; a Stop with pending background work does not close it.
* IDE UI dispatch, native Windows execution, and an Antigravity plugin bundle remain unverified or unimplemented; this integration uses the MCP connector and bundled hook scripts only. Native capture behavior above is verified against Antigravity CLI 1.3.0.

## Troubleshooting

> [accordion] Do I need to run both connect commands?
>
> No. connect antigravity and connect antigravity-cli write the same ~/.gemini/config/mcp_config.json and the same ~/.gemini/config/hooks.json, so running either one wires both surfaces. Run both only if you want each adapter's own detection check and protocol note to confirm its surface is present.

> [accordion] Hooks file rejected after manual edits
>
> Wrapping a lifecycle event (PreInvocation, PostInvocation, Stop) in the { matcher, hooks } form makes agy read the wrapper as a handler and reject the whole file, disabling every other bundle in it. Keep lifecycle events as flat handler lists and let the installer manage the agentmemory bundle.

Adapter sources: src/cli/connect/antigravity.ts, src/cli/connect/antigravity-cli.ts, merge engine in src/cli/connect/antigravity-hooks.ts. Hook manifest: plugin/hooks/hooks.antigravity.json. Setup and limits: docs/plugins/antigravity.md.
