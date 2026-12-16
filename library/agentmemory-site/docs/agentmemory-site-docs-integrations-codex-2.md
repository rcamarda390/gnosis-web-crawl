---
title: "Codex CLI: Codex hook trust and compatibility"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/codex.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Codex CLI: Codex hook trust and compatibility."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex.md
---

# Codex CLI

> Source: https://www.agent-memory.dev/docs/integrations/codex.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Codex CLI: Codex hook trust and compatibility.

## Codex hook trust and compatibility

Native plugin hook dispatch is verified with Codex CLI 0.150.1. Desktop behavior depends on its bundled runtime; check /hooks and confirm a captured event before enabling the global-hooks workaround below.
> [!WARNING]
>
> \*\*Trust the plugin hooks before expecting capture.\*\* Launch codex (the TUI) once after install; it shows "Hooks need review: N hooks are new or changed", and you choose \*\*Trust all and continue\*\*. Codex records a per-hook trusted\_hash in config.toml, and only trusted hooks execute. codex exec never shows this prompt, so hooks stay silently inert on exec-only usage until the TUI approval happens. The approval also re-triggers whenever a hook command changes (including the path refresh after upgrading agentmemory).
If your host still needs global hooks, mirror the commands into ~/.codex/hooks.json:
```bash theme={"dark"}
agentmemory connect codex --with-hooks
```
When the agentmemory MCP entry is already wired, that call returns immediately and skips hook installation. Add --force to reach it in that case:
```bash theme={"dark"}
agentmemory connect codex --with-hooks --force
```
> [!NOTE]
>
> --force also strips and rewrites the agentmemory MCP block, and the merged hook entries reference absolute, version-embedding paths. Review any custom agentmemory endpoint settings before using --force, and re-run the command after upgrading agentmemory to refresh the paths, then re-approve in the TUI. Enable either native plugin hooks or the global copy, not both, to avoid duplicate capture.

## Test an unreleased build

For contributors validating a change before it reaches npm. From a checkout, with Node.js 20+ and zip available:
```bash theme={"dark"}
npm install --legacy-peer-deps --no-audit --no-fund
npm run plugin:pack:codex
```
This builds dist/plugins/agentmemory-codex-local/ plus a versioned ZIP containing the bundled bridge, the 18 shared skills, and the six supported hook scripts; it excludes the Claude and Copilot manifests so their defaults cannot override Codex configuration. Keep the daemon you are testing against built from the same checkout (node dist/cli.mjs), since the published npm package can lag the checkout.
Install the packaged build through a local marketplace (agentmemory-local-preview names this test-only marketplace; it is not an npm package or a public listing):
```bash theme={"dark"}
codex plugin marketplace add ./dist/plugins
codex plugin add agentmemory@agentmemory-local-preview
```
Restart Codex and confirm the MCP connection and one captured hook event. Codex copies the plugin into its cache on install, so editing the source folder alone does not update it: rebuild and reinstall after further changes.

## Troubleshooting

> [accordion] MCP tools work but no observations are captured
>
> Two causes, in order of likelihood. First, the hooks were never trusted: codex runs only hooks with a recorded trusted\_hash, and the "Hooks need review" prompt appears only in the interactive TUI, so launch codex once and choose Trust all (a codex exec-only workflow never sees the prompt and the hooks stay inert, while codex still prints hook: ... Completed for other tools' trusted hooks, which is easy to misread). Second, native plugin hook dispatch depends on your Codex build. Check /hooks for a captured event, and if it stays empty, run connect codex --with-hooks (add --force if MCP is already wired) to mirror the hooks into ~/.codex/hooks.json, then trust them in the TUI.
> [accordion] Hooks fallback skipped: could not locate bundled plugin/ directory
>
> The installer resolves the bundled plugin/ directory of the installed @agentmemory/agentmemory package. Reinstall the package (npm install -g @agentmemory/agentmemory) and re-run. The MCP wiring is applied regardless of this skip.
Adapter source: src/cli/connect/codex.ts and src/cli/connect/codex-hooks.ts. Hook manifest: plugin/hooks/hooks.codex.json.
